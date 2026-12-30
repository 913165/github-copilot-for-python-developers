from datetime import date, timedelta

from sqlmodel import Session, select

from shed.models import Loan, Member, Tool
from shed.settings import settings


class ShedError(Exception):
    pass


class NotFoundError(ShedError):
    pass


def list_tools(session: Session) -> list[tuple[Tool, bool]]:
    is_lent = (
        select(Loan.id)
        .where(Loan.tool_id == Tool.id, Loan.returned_on.is_(None))
        .exists()
    )
    rows = session.exec(select(Tool, is_lent)).all()
    return [(tool, not lent) for tool, lent in rows]


def borrow_tool(
    session: Session,
    member_id: int,
    tool_id: int,
    today: date,
) -> Loan:
    member = session.exec(
        select(Member).where(Member.id == member_id).with_for_update()
    ).first()
    if member is None:
        raise NotFoundError("Member does not exist")

    tool = session.exec(
        select(Tool).where(Tool.id == tool_id).with_for_update()
    ).first()
    if tool is None:
        raise NotFoundError("Tool does not exist")

    open_loan = session.exec(
        select(Loan).where(
            Loan.tool_id == tool_id,
            Loan.returned_on.is_(None),
        )
    ).first()
    if open_loan is not None:
        raise ShedError("Tool is already lent")

    open_loans = session.exec(
        select(Loan).where(
            Loan.member_id == member_id,
            Loan.returned_on.is_(None),
        )
    ).all()
    if len(open_loans) >= settings.max_loans:
        raise ShedError("Member already has the maximum number of loans")

    loan = Loan(
        tool_id=tool_id,
        member_id=member_id,
        borrowed_on=today,
        due_on=today + timedelta(days=settings.loan_days),
    )
    session.add(loan)
    session.commit()
    session.refresh(loan)
    return loan


def return_tool(
    session: Session,
    member_id: int,
    tool_id: int,
    today: date,
) -> Loan:
    loan = session.exec(
        select(Loan).where(
            Loan.tool_id == tool_id,
            Loan.member_id == member_id,
            Loan.returned_on.is_(None),
        )
    ).first()

    if loan is None:
        raise ShedError("This member does not have an open loan for the tool")

    loan.returned_on = today
    session.add(loan)
    session.commit()
    session.refresh(loan)
    return loan


def overdue_loans(session: Session, today: date) -> list[Loan]:
    return list(
        session.exec(
            select(Loan).where(
                Loan.returned_on.is_(None),
                Loan.due_on < today,
            )
        ).all()
    )
