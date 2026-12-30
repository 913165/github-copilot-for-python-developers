from datetime import datetime
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Response
from pydantic import EmailStr
from sqlmodel import Field, Session, SQLModel, select

from bookings.models import Booking, BookingBase, Course, CourseBase, CoursePublic
from bookings.service import book, free_seats
from db import get_session

app = FastAPI(title="Evening School")

SessionDep = Annotated[Session, Depends(get_session)]


class BookingInput(SQLModel):
    guest_name: str = Field(min_length=2, max_length=60)
    email: EmailStr = Field(max_length=120)


@app.post("/courses", status_code=201, response_model=CoursePublic)
def create_course(data: CourseBase, session: SessionDep):
    course = Course.model_validate(data)
    session.add(course)
    session.commit()
    session.refresh(course)
    return CoursePublic.model_validate(course, update={"free": course.seats})


@app.get("/courses", response_model=list[CoursePublic])
def list_courses(session: SessionDep):
    statement = select(Course).where(Course.start > datetime.now()).order_by(Course.start, Course.id)
    courses = session.exec(statement).all()
    return [
        CoursePublic.model_validate(course, update={"free": free_seats(session, course)})
        for course in courses
    ]


@app.post("/courses/{course_id}/bookings", status_code=201)
def create_booking(course_id: int, data: BookingInput, session: SessionDep):
    booking = BookingBase(course_id=course_id, **data.model_dump())
    try:
        return book(session, booking)
    except LookupError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error
    except ValueError as error:
        raise HTTPException(status_code=409, detail=str(error)) from error


@app.delete("/bookings/{booking_id}", status_code=204)
def delete_booking(booking_id: int, session: SessionDep):
    booking = session.get(Booking, booking_id)
    if booking is None:
        raise HTTPException(status_code=404, detail="Booking not found")
    session.delete(booking)
    session.commit()
    return Response(status_code=204)
