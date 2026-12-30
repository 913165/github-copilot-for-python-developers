from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
THINGS = []


class Thing(BaseModel):
    name: str
    place: str
    color: str = "unknown"


@app.get("/things")
def get_things():
    return THINGS


@app.post("/things", status_code=201)
def add_thing(thing: Thing):
    THINGS.append(thing)
    return {"number": len(THINGS), "thing": thing}
