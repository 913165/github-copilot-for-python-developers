import os
import sqlite3
from contextlib import closing
from datetime import datetime, timedelta, timezone

import jwt
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pwdlib import PasswordHash
from pydantic import BaseModel

load_dotenv()

SECRET_KEY = os.environ["SECRET_KEY"]
hasher = PasswordHash.recommended()
DUMMY_HASH = hasher.hash("dummy password")
app = FastAPI()


class User(BaseModel):
    email: str
    password: str


def query(sql, values=()):
    with closing(sqlite3.connect("good_login.db")) as connection, connection:
        return connection.execute(sql, values).fetchall()


query("CREATE TABLE IF NOT EXISTS users (email TEXT PRIMARY KEY, password_hash TEXT)")


@app.post("/users", status_code=201)
def create_user(user: User):
    password_hash = hasher.hash(user.password)
    query("INSERT OR IGNORE INTO users VALUES (?, ?)", (user.email, password_hash))


@app.post("/login")
def login(user: User):
    rows = query("SELECT password_hash FROM users WHERE email = ?", (user.email,))
    password_hash = rows[0][0] if rows else DUMMY_HASH
    password_ok = hasher.verify(user.password, password_hash)
    if not rows or not password_ok:
        raise HTTPException(status_code=401, detail="Wrong email or password")
    payload = {"sub": user.email, "exp": datetime.now(timezone.utc) + timedelta(minutes=30)}
    return {"token": jwt.encode(payload, SECRET_KEY, algorithm="HS256")}
