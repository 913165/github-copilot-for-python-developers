from datetime import UTC, datetime, timedelta
from typing import Annotated

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from pwdlib import PasswordHash
from sqlmodel import Session

from shed.db import get_session
from shed.models import Member
from shed.settings import settings

password_hash = PasswordHash.recommended()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


def hash_password(password: str) -> str:
    return password_hash.hash(password)


def check_password(password: str, stored_hash: str) -> bool:
    if not stored_hash:
        return False
    return password_hash.verify(password, stored_hash)


def make_token(member_id: int) -> str:
    payload = {
        "sub": str(member_id),
        "exp": datetime.now(UTC) + timedelta(minutes=60),
    }
    return jwt.encode(payload, settings.secret_key.get_secret_value(), algorithm="HS256")


def get_current_member(
    token: Annotated[str, Depends(oauth2_scheme)],
    session: Annotated[Session, Depends(get_session)],
) -> Member:
    error = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or expired token",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = jwt.decode(
            token,
            settings.secret_key.get_secret_value(),
            algorithms=["HS256"],
            options={"require": ["sub", "exp"]},
        )
        member_id = int(payload["sub"])
    except (jwt.InvalidTokenError, ValueError, TypeError):
        raise error

    member = session.get(Member, member_id)
    if member is None:
        raise error
    return member


def get_admin(member: Annotated[Member, Depends(get_current_member)]) -> Member:
    if not member.is_admin:
        raise HTTPException(status_code=403, detail="Admin access required")
    return member


CurrentMember = Annotated[Member, Depends(get_current_member)]
AdminMember = Annotated[Member, Depends(get_admin)]
