from typing import Annotated

import jwt
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, select

from club.models import User, UserCreate, UserPublic
from club.security import check_password, create_token, hash_password, read_token
from db import get_session

router = APIRouter()

SessionDep = Annotated[Session, Depends(get_session)]

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

DUMMY_HASH = hash_password("dummy password")


def unauthorized(detail: str):
    return HTTPException(
        status_code=401,
        detail=detail,
        headers={"WWW-Authenticate": "Bearer"},
    )


def current_user(token: Annotated[str, Depends(oauth2_scheme)], session: SessionDep):
    try:
        user_id = read_token(token)
    except jwt.InvalidTokenError:
        raise unauthorized("Invalid token")
    user = session.get(User, user_id)
    if user is None:
        raise unauthorized("Invalid token")
    return user


def require_admin(user: Annotated[User, Depends(current_user)]):
    if user.role != "admin":
        raise HTTPException(status_code=403, detail="Admins only")
    return user


AdminDep = Annotated[User, Depends(require_admin)]


@router.post("/users", status_code=201, response_model=UserPublic)
def create_user(data: UserCreate, session: SessionDep):
    user = User(
        name=data.name,
        email=data.email.lower(),
        password_hash=hash_password(data.password),
    )
    session.add(user)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(status_code=409, detail="Email already exists")
    session.refresh(user)
    return user


@router.post("/token")
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], session: SessionDep):
    statement = select(User).where(User.email == form.username.lower())
    user = session.exec(statement).first()
    password_hash = user.password_hash if user else DUMMY_HASH
    password_ok = check_password(form.password, password_hash)
    if user is None or not password_ok:
        raise unauthorized("Wrong email or password")
    return {"access_token": create_token(user.id), "token_type": "bearer"}


@router.get("/me", response_model=UserPublic)
def me(user: Annotated[User, Depends(current_user)]):
    return user
