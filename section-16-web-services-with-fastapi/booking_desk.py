from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

BOOKINGS = {
    1: {"name": "Emma", "guests": 4, "time": "19:30"},
    2: {"name": "Oliver", "guests": 2, "time": "18:00"},
}


class Booking(BaseModel):
    name: str
    guests: int
    time: str


class BookingChange(BaseModel):
    name: str | None = None
    guests: int | None = None
    time: str | None = None


@app.get("/bookings")
def get_bookings():
    return BOOKINGS


@app.put("/bookings/{number}")
def replace_booking(number: int, booking: Booking):
    BOOKINGS[number] = booking.model_dump()
    return BOOKINGS[number]


@app.patch("/bookings/{number}")
def change_booking(number: int, change: BookingChange):
    BOOKINGS[number].update(change.model_dump(exclude_unset=True))
    return BOOKINGS[number]


@app.delete("/bookings/{number}", status_code=204)
def delete_booking(number: int):
    del BOOKINGS[number]
