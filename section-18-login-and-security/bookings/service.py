from sqlalchemy import func
from sqlmodel import Session, select

from bookings.models import Booking, BookingPublic, Course
from club.models import User


def free_seats(session: Session, course: Course):
    statement = select(func.count()).select_from(Booking).where(Booking.course_id == course.id)
    return course.seats - session.exec(statement).one()


def book(session: Session, course_id: int, user: User):
    statement = select(Course).where(Course.id == course_id).with_for_update()
    course = session.exec(statement).one_or_none()
    if course is None:
        raise LookupError("Course not found")

    statement = select(Booking.id).where(
        Booking.course_id == course_id,
        Booking.user_id == user.id,
    )
    if session.exec(statement).first() is not None:
        raise ValueError("You have already booked this course")
    if free_seats(session, course) <= 0:
        raise ValueError("This course is full")

    booking = Booking(course_id=course_id, user_id=user.id)
    session.add(booking)
    session.commit()
    session.refresh(booking)
    return booking


def cancel(session: Session, booking_id: int, user: User):
    booking = session.get(Booking, booking_id)
    if booking is None or (user.role != "admin" and booking.user_id != user.id):
        raise LookupError("Booking not found")
    session.delete(booking)
    session.commit()


def my_bookings(session: Session, user: User):
    statement = (
        select(Booking.id, Booking.course_id, Course.title)
        .join(Course, Booking.course_id == Course.id)
        .where(Booking.user_id == user.id)
        .order_by(Course.start, Booking.id)
    )
    return [
        BookingPublic(id=booking_id, course_id=course_id, title=title)
        for booking_id, course_id, title in session.exec(statement)
    ]
