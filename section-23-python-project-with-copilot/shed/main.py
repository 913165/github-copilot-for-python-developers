from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from datetime import date
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Request, Response
from fastapi.responses import FileResponse, JSONResponse
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.exc import IntegrityError
from sqlmodel import select

from shed.db import SessionDep, make_tables
from shed.models import (
    Loan,
    Member,
    MemberCreate,
    MemberPublic,
    Token,
    Tool,
    ToolCreate,
    ToolPublic,
)
from shed.security import (
    AdminMember,
    CurrentMember,
    check_password,
    hash_password,
    make_token,
)
from shed.services import (
    NotFoundError,
    ShedError,
    borrow_tool,
    list_tools,
    overdue_loans,
    return_tool,
)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    make_tables()
    yield


app = FastAPI(lifespan=lifespan)


@app.exception_handler(ShedError)
async def shed_error_handler(request: Request, error: ShedError) -> JSONResponse:
    status_code = 404 if isinstance(error, NotFoundError) else 409
    return JSONResponse(status_code=status_code, content={"detail": str(error)})


def public_tool(tool: Tool, is_free: bool) -> ToolPublic:
    assert tool.id is not None
    return ToolPublic(
        id=tool.id,
        name=tool.name,
        description=tool.description,
        is_free=is_free,
    )


@app.post("/signup", status_code=201)
def signup(data: MemberCreate, session: SessionDep) -> MemberPublic:
    existing = session.exec(select(Member).where(Member.email == data.email)).first()
    if existing is not None:
        raise HTTPException(status_code=409, detail="Email is already taken")

    member = Member(
        name=data.name,
        email=data.email,
        password_hash=hash_password(data.password),
        is_admin=False,
    )
    session.add(member)

    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        existing = session.exec(select(Member).where(Member.email == data.email)).first()
        if existing is not None:
            raise HTTPException(status_code=409, detail="Email is already taken")
        raise

    session.refresh(member)
    assert member.id is not None
    return MemberPublic(id=member.id, name=member.name)


@app.post("/token")
def token(
    form: Annotated[OAuth2PasswordRequestForm, Depends()],
    session: SessionDep,
) -> Token:
    member = session.exec(select(Member).where(Member.email == form.username)).first()
    if member is None or not check_password(form.password, member.password_hash):
        raise HTTPException(
            status_code=401,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    assert member.id is not None
    return Token(access_token=make_token(member.id), token_type="bearer")


@app.get("/tools")
def get_tools(session: SessionDep) -> list[ToolPublic]:
    return [public_tool(tool, is_free) for tool, is_free in list_tools(session)]


@app.post("/tools", status_code=201)
def create_tool(
    data: ToolCreate, member: CurrentMember, session: SessionDep
) -> ToolPublic:
    assert member.id is not None
    tool = Tool(name=data.name, description=data.description, owner_id=member.id)
    session.add(tool)
    session.commit()
    session.refresh(tool)
    return public_tool(tool, True)


@app.post("/tools/{tool_id}/borrow")
def borrow(tool_id: int, member: CurrentMember, session: SessionDep) -> Loan:
    assert member.id is not None
    return borrow_tool(session, member.id, tool_id, date.today())


@app.post("/tools/{tool_id}/return")
def return_loan(tool_id: int, member: CurrentMember, session: SessionDep) -> Loan:
    assert member.id is not None
    return return_tool(session, member.id, tool_id, date.today())


@app.get("/loans/overdue")
def get_overdue_loans(admin: AdminMember, session: SessionDep) -> list[Loan]:
    return overdue_loans(session, date.today())


@app.delete("/members/{member_id}", status_code=204)
def delete_member(member_id: int, admin: AdminMember, session: SessionDep) -> Response:
    member = session.get(Member, member_id)
    if member is None:
        raise HTTPException(status_code=404, detail="Member does not exist")

    open_loan = session.exec(
        select(Loan).where(Loan.member_id == member_id, Loan.returned_on.is_(None))
    ).first()
    if open_loan is not None:
        raise HTTPException(status_code=409, detail="Member has open loans")

    owned_tool = session.exec(select(Tool).where(Tool.owner_id == member_id)).first()
    if owned_tool is not None:
        raise HTTPException(status_code=409, detail="Member owns tools")

    past_loan = session.exec(select(Loan).where(Loan.member_id == member_id)).first()
    if past_loan is not None:
        raise HTTPException(status_code=409, detail="Member has loan history")

    session.delete(member)
    session.commit()
    return Response(status_code=204)


app.get("/")(lambda: FileResponse("shed/static/index.html"))
