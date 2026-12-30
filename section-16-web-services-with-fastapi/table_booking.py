from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator

app = FastAPI()
BOOKINGS = []


class Booking(BaseModel):
    name: str = Field(min_length=2, max_length=40)
    guests: int = Field(ge=1, le=8)
    time: str = Field(pattern=r"^\d{2}:\d{2}$")

    @field_validator("time")
    @classmethod
    def check_time(cls, value):
        if not "17:00" <= value <= "21:30" or int(value[3:]) >= 60:
            raise ValueError("Time must be valid and between 17:00 and 21:30")
        return value


@app.post("/bookings", status_code=201)
def add_booking(booking: Booking):
    BOOKINGS.append(booking)
    return {"number": len(BOOKINGS), "booking": booking}
