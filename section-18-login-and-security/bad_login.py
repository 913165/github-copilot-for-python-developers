import sqlite3
from contextlib import closing
from datetime import datetime, timedelta, timezone

import jwt
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

SECRET_KEY = "fake-secret-only-for-this-exercise"
app = FastAPI()


class User(BaseModel):
    email: str
    password: str


def query(sql, values=()):
    with closing(sqlite3.connect("bad_login.db")) as connection, connection:
        return connection.execute(sql, values).fetchall()


query("CREATE TABLE IF NOT EXISTS users (email TEXT PRIMARY KEY, password TEXT)")


@app.post("/users", status_code=201)
def create_user(user: User):
    query("INSERT OR IGNORE INTO users VALUES (?, ?)", (user.email, user.password))


@app.post("/login")
def login(user: User):
    rows = query(f"SELECT password FROM users WHERE email = '{user.email}'")
    if not rows:
        raise HTTPException(status_code=401, detail="Email does not exist")
    if rows[0][0] != user.password:
        raise HTTPException(status_code=401, detail="Wrong password")
    payload = {"sub": user.email, "exp": datetime.now(timezone.utc) + timedelta(minutes=30)}
    return {"token": jwt.encode(payload, SECRET_KEY, algorithm="HS256")}


@app.get("/users")
def list_users():
    return query("SELECT * FROM users")
