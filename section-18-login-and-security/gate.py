import os
import secrets
from typing import Annotated

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import HTTPBasic, HTTPBasicCredentials

load_dotenv()

gate_user = os.environ["GATE_USER"]
gate_password = os.environ["GATE_PASSWORD"]

app = FastAPI()
security = HTTPBasic()


def check_gate(credentials: Annotated[HTTPBasicCredentials, Depends(security)]):
    user_ok = secrets.compare_digest(
        credentials.username.encode("utf-8"), gate_user.encode("utf-8")
    )
    password_ok = secrets.compare_digest(
        credentials.password.encode("utf-8"), gate_password.encode("utf-8")
    )
    if not (user_ok and password_ok):
        raise HTTPException(
            status_code=401,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Basic"},
        )
    return credentials.username


@app.get("/")
def home():
    return {"message": "Welcome"}


@app.get("/secret")
def secret(user: Annotated[str, Depends(check_gate)]):
    return {"message": f"Hello, {user}"}
