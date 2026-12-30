from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

animals = {"Lion": "meat", "Penguin": "fish"}
prices = {"adult": 18, "child": 9}


class Ticket(BaseModel):
    kind: str
    count: int = Field(gt=0)


@app.get("/animals")
def list_animals():
    return list(animals)


@app.get("/animals/{name}")
def get_animal(name: str):
    if name not in animals:
        raise HTTPException(status_code=404, detail="Animal not found")
    return {"name": name, "food": animals[name]}


@app.get("/tickets/prices")
def ticket_prices():
    return prices


@app.post("/tickets")
def buy_tickets(ticket: Ticket):
    if ticket.kind not in prices:
        raise HTTPException(status_code=404, detail="Ticket kind not found")
    return {"total": prices[ticket.kind] * ticket.count}
