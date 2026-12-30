from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

router = APIRouter(prefix="/tickets", tags=["tickets"])

prices = {"adult": 18, "child": 9}


class Ticket(BaseModel):
    kind: str
    count: int = Field(gt=0)


@router.get("/prices")
def ticket_prices():
    return prices


@router.post("")
def buy_tickets(ticket: Ticket):
    if ticket.kind not in prices:
        raise HTTPException(status_code=404, detail="Ticket kind not found")
    return {"total": prices[ticket.kind] * ticket.count}
