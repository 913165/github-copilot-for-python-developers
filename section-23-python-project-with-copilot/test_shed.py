import os
from collections.abc import Iterator
from datetime import date, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel

temp_dir = TemporaryDirectory()
os.environ["SECRET_KEY"] = "test-key-not-for-production-1234567890"
os.environ["DATABASE_URL"] = f"sqlite:///{Path(temp_dir.name) / 'test.db'}"

from shed.db import engine
from shed.main import app
from shed.services import overdue_loans


@pytest.fixture
def client() -> Iterator[TestClient]:
    SQLModel.metadata.drop_all(engine)
    with TestClient(app) as test_client:
        yield test_client


def login(client: TestClient, name: str) -> dict[str, str]:
    email = f"{name.lower()}@example.com"
    response = client.post(
        "/signup",
        json={"name": name, "email": email, "password": "test-password"},
    )
    assert response.status_code == 201

    response = client.post(
        "/token",
        data={"username": email, "password": "test-password"},
    )
    assert response.status_code == 200
    return {"Authorization": f"Bearer {response.json()['access_token']}"}


def add_tool(client: TestClient, headers: dict[str, str], name: str) -> int:
    response = client.post(
        "/tools",
        headers=headers,
        json={"name": name, "description": ""},
    )
    assert response.status_code == 201
    return int(response.json()["id"])


def test_lent_tool(client: TestClient) -> None:
    noah = login(client, "Noah")
    olivia = login(client, "Olivia")
    tool_id = add_tool(client, noah, "Drill")

    assert client.post(f"/tools/{tool_id}/borrow", headers=noah).status_code == 200
    assert client.post(f"/tools/{tool_id}/borrow", headers=olivia).status_code == 409


def test_fourth_loan(client: TestClient) -> None:
    noah = login(client, "Noah")

    for number in range(4):
        tool_id = add_tool(client, noah, f"Tool {number}")
        response = client.post(f"/tools/{tool_id}/borrow", headers=noah)
        assert response.status_code == (200 if number < 3 else 409)


def test_only_borrower_can_return(client: TestClient) -> None:
    noah = login(client, "Noah")
    olivia = login(client, "Olivia")
    tool_id = add_tool(client, noah, "Drill")

    assert client.post(f"/tools/{tool_id}/borrow", headers=noah).status_code == 200
    assert client.post(f"/tools/{tool_id}/return", headers=olivia).status_code == 409
    assert client.post(f"/tools/{tool_id}/return", headers=noah).status_code == 200


def test_borrow_without_token(client: TestClient) -> None:
    noah = login(client, "Noah")
    tool_id = add_tool(client, noah, "Drill")

    assert client.post(f"/tools/{tool_id}/borrow").status_code == 401


def test_overdue_requires_admin(client: TestClient) -> None:
    noah = login(client, "Noah")

    assert client.get("/loans/overdue", headers=noah).status_code == 403


def test_overdue_loans(client: TestClient) -> None:
    noah = login(client, "Noah")
    tool_id = add_tool(client, noah, "Drill")
    response = client.post(f"/tools/{tool_id}/borrow", headers=noah)
    assert response.status_code == 200

    loan = response.json()
    later = date.fromisoformat(loan["borrowed_on"]) + timedelta(days=15)

    with Session(engine) as session:
        overdue = overdue_loans(session, later)
        assert len(overdue) == 1
        assert overdue[0].id == loan["id"]
