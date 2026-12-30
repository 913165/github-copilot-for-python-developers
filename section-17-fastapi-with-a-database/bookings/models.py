from pydantic import EmailStr, NaiveDatetime
from sqlalchemy import UniqueConstraint
from sqlmodel import Field, SQLModel


class CourseBase(SQLModel):
    title: str = Field(min_length=3, max_length=80)
    start: NaiveDatetime
    seats: int = Field(ge=1, le=100)


class Course(CourseBase, table=True):
    id: int | None = Field(default=None, primary_key=True)


class BookingBase(SQLModel):
    course_id: int = Field(foreign_key="course.id")
    guest_name: str = Field(min_length=2, max_length=60)
    email: EmailStr = Field(max_length=120)


class Booking(BookingBase, table=True):
    __table_args__ = (
        UniqueConstraint("course_id", "email", name="uq_booking_course_email"),
    )

    id: int | None = Field(default=None, primary_key=True)


class CoursePublic(CourseBase):
    id: int
    free: int
