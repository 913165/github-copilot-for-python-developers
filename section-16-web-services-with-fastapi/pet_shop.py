from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException


def check_key(x_shop_key: str = Header(default="")):
    if x_shop_key != "demo-key":
        raise HTTPException(status_code=401, detail="Invalid shop key")


app = FastAPI(dependencies=[Depends(check_key)])


def check_limit(limit: int = 10):
    if not 1 <= limit <= 100:
        raise HTTPException(status_code=400, detail="Limit must be between 1 and 100")
    return limit


@app.get("/dogs")
def dogs(limit: Annotated[int, Depends(check_limit)]):
    return ["Buddy", "Max", "Daisy"][:limit]


@app.get("/cats")
def cats(limit: Annotated[int, Depends(check_limit)]):
    return ["Luna", "Milo", "Cleo"][:limit]


@app.get("/fish")
def fish(limit: Annotated[int, Depends(check_limit)]):
    return ["Bubbles", "Finn", "Coral"][:limit]
