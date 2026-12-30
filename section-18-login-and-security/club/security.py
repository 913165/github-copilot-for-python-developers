import os
from datetime import datetime, timedelta, timezone

import jwt
from dotenv import load_dotenv
from pwdlib import PasswordHash

load_dotenv()

SECRET_KEY = os.environ["SECRET_KEY"]

hasher = PasswordHash.recommended()


def hash_password(password: str):
    return hasher.hash(password)


def check_password(password: str, password_hash: str):
    return hasher.verify(password, password_hash)


def create_token(user_id: int):
    expires = datetime.now(timezone.utc) + timedelta(minutes=30)
    payload = {"sub": str(user_id), "exp": expires}
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")


def read_token(token: str):
    payload = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=["HS256"],
        options={"require": ["sub", "exp"]},
    )
    return int(payload["sub"])
