from datetime import datetime
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Response
from sqlmodel import Session, select

from bookings.models import Booking, BookingPublic, Course, CourseBase, CoursePublic
from bookings.service import book, cancel, free_seats, my_bookings
from club.login import AdminDep, current_user, router as login_router
from club.models import User
from db import get_session

app = FastAPI(title="Evening School")
app.include_router(login_router)

SessionDep = Annotated[Session, Depends(get_session)]
UserDep = Annotated[User, Depends(current_user)]


@app.post("/courses", status_code=201, response_model=CoursePublic)
def create_course(data: CourseBase, admin: AdminDep, session: SessionDep):
    course = Course.model_validate(data)
    session.add(course)
    session.commit()
    session.refresh(course)
    return CoursePublic.model_validate(course, update={"free": course.seats})


@app.get("/courses", response_model=list[CoursePublic])
def list_courses(session: SessionDep):
    statement = (
        select(Course)
        .where(Course.start > datetime.now())
        .order_by(Course.start, Course.id)
    )
    courses = session.exec(statement).all()
    return [
        CoursePublic.model_validate(course, update={"free": free_seats(session, course)})
        for course in courses
    ]


@app.post("/courses/{course_id}/bookings", status_code=201, response_model=BookingPublic)
def create_booking(course_id: int, user: UserDep, session: SessionDep):
    try:
        booking = book(session, course_id, user)
    except LookupError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error
    except ValueError as error:
        raise HTTPException(status_code=409, detail=str(error)) from error
    course = session.get(Course, booking.course_id)
    return BookingPublic(id=booking.id, course_id=booking.course_id, title=course.title)


@app.get("/my/bookings", response_model=list[BookingPublic])
def list_my_bookings(user: UserDep, session: SessionDep):
    return my_bookings(session, user)


@app.delete("/bookings/{booking_id}", status_code=204)
def delete_booking(booking_id: int, user: UserDep, session: SessionDep):
    try:
        cancel(session, booking_id, user)
    except LookupError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error
    return Response(status_code=204)
