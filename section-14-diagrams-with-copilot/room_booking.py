from dataclasses import dataclass, field
from datetime import date, time
from enum import Enum


class BookingStatus(Enum):
    PLANNED = "planned"
    CONFIRMED = "confirmed"
    CANCELLED = "cancelled"
    FINISHED = "finished"


@dataclass
class Room:
    name: str
    seats: int


@dataclass
class Employee:
    name: str
    email: str


@dataclass
class Booking:
    room: Room
    employee: Employee
    day: date
    hour: time
    guests: list[Employee] = field(default_factory=list)
    status: BookingStatus = field(default=BookingStatus.PLANNED, init=False)

    def confirm(self):
        if self.status != BookingStatus.PLANNED:
            raise ValueError("Only a planned booking can be confirmed")
        self.status = BookingStatus.CONFIRMED

    def cancel(self):
        if self.status not in (BookingStatus.PLANNED, BookingStatus.CONFIRMED):
            raise ValueError("Only a planned or confirmed booking can be cancelled")
        self.status = BookingStatus.CANCELLED
