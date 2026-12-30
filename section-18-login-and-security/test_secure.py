from datetime import datetime, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine, select
from sqlmodel.pool import StaticPool

from bookings.main import app
from club.models import User
from db import get_session


@pytest.fixture
def session():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session
    engine.dispose()


@pytest.fixture
def client(session):
    def override_session():
        yield session

    app.dependency_overrides[get_session] = override_session
    with TestClient(app) as client:
        yield client
    app.dependency_overrides.pop(get_session, None)


def login(client, name):
    email = f"{name.lower()}@example.com"
    response = client.post(
        "/users",
        json={"name": name, "email": email, "password": "secret-password"},
    )
    assert response.status_code == 201
    response = client.post(
        "/token",
        data={"username": email, "password": "secret-password"},
    )
    assert response.status_code == 200
    return {"Authorization": f"Bearer {response.json()['access_token']}"}


def make_admin(client, session):
    headers = login(client, "Admin")
    user = session.exec(select(User).where(User.email == "admin@example.com")).one()
    user.role = "admin"
    session.add(user)
    session.commit()
    return headers


def make_course(client, headers):
    response = client.post(
        "/courses",
        headers=headers,
        json={
            "title": "Evening Tennis",
            "start": (datetime.now() + timedelta(days=1)).isoformat(),
            "seats": 3,
        },
    )
    assert response.status_code == 201
    return response.json()["id"]


def test_no_login(client):
    assert client.get("/my/bookings").status_code == 401


def test_member_cannot_make_course(client):
    headers = login(client, "Emma")
    response = client.post(
        "/courses",
        headers=headers,
        json={
            "title": "Evening Tennis",
            "start": (datetime.now() + timedelta(days=1)).isoformat(),
            "seats": 3,
        },
    )
    assert response.status_code == 403


def test_jack_cannot_cancel_emmas_booking(client, session):
    admin = make_admin(client, session)
    course_id = make_course(client, admin)
    emma = login(client, "Emma")
    response = client.post(f"/courses/{course_id}/bookings", headers=emma)
    booking_id = response.json()["id"]

    jack = login(client, "Jack")
    response = client.delete(f"/bookings/{booking_id}", headers=jack)
    assert response.status_code == 404


def test_emma_can_cancel_own_booking(client, session):
    admin = make_admin(client, session)
    course_id = make_course(client, admin)
    emma = login(client, "Emma")
    response = client.post(f"/courses/{course_id}/bookings", headers=emma)
    booking_id = response.json()["id"]

    response = client.delete(f"/bookings/{booking_id}", headers=emma)
    assert response.status_code == 204
