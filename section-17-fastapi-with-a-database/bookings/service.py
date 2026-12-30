from sqlalchemy import func
from sqlmodel import Session, select

from bookings.models import Booking, BookingBase, Course


def free_seats(session: Session, course: Course):
    statement = select(func.count()).select_from(Booking).where(Booking.course_id == course.id)
    return course.seats - session.exec(statement).one()


def book(session: Session, data: BookingBase):
    statement = select(Course).where(Course.id == data.course_id).with_for_update()
    course = session.exec(statement).one_or_none()
    if course is None:
        raise LookupError("Course not found")

    statement = select(Booking).where(
        Booking.course_id == course.id,
        Booking.email == data.email,
    )
    if session.exec(statement).first() is not None:
        raise ValueError("This email has already booked this course")
    if free_seats(session, course) <= 0:
        raise ValueError("This course is full")

    booking = Booking.model_validate(data)
    session.add(booking)
    session.commit()
    session.refresh(booking)
    return booking
