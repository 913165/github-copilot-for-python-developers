from pydantic import NaiveDatetime
from sqlalchemy import UniqueConstraint
from sqlmodel import Field, SQLModel

from club.models import User


class CourseBase(SQLModel):
    title: str = Field(min_length=3, max_length=80)
    start: NaiveDatetime
    seats: int = Field(ge=1, le=100)


class Course(CourseBase, table=True):
    id: int | None = Field(default=None, primary_key=True)


class BookingBase(SQLModel):
    course_id: int = Field(foreign_key="course.id")
    user_id: int = Field(foreign_key="user.id")


class Booking(BookingBase, table=True):
    __table_args__ = (
        UniqueConstraint("course_id", "user_id", name="uq_booking_course_user"),
    )

    id: int | None = Field(default=None, primary_key=True)


class BookingPublic(SQLModel):
    id: int
    course_id: int
    title: str


class CoursePublic(CourseBase):
    id: int
    free: int
