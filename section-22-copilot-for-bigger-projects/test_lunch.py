import os
from pathlib import Path
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

db_path = Path(__file__).resolve().parent / f"test_lunch_{uuid4().hex}.db"
os.environ["SECRET_KEY"] = "test-secret"
os.environ["DATABASE_URL"] = f"sqlite:///{db_path.as_posix()}"

from lunch.db import engine
from lunch.main import app


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client
    engine.dispose()
    db_path.unlink(missing_ok=True)


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_order(client):
    response = client.post("/orders", json={"name": "Sam", "dish": "Soup"})
    assert response.status_code == 200
    assert response.json()["id"] is not None
    assert response.json()["dish"] == "Soup"


def test_empty_report(client):
    response = client.get("/report")
    assert response.status_code == 200
    assert response.json() == {"orders_per_dish": 0}


def test_today_includes_new_order(client: TestClient) -> None:
    order = client.post(
        "/orders", json={"name": "Emma", "dish": "Tomato soup"}
    ).json()

    response = client.get("/orders/today")

    assert any(item["id"] == order["id"] for item in response.json())


def test_today_without_orders(client: TestClient) -> None:
    response = client.get("/orders/today")

    assert response.json() == []


def test_delete_order_returns_204_and_removes_order(client: TestClient) -> None:
    response = client.post(
        "/orders",
        json={"name": "Emma", "dish": "Tomato soup"},
    )
    order_id = response.json()["id"]

    delete_response = client.delete(f"/orders/{order_id}")

    assert delete_response.status_code == 204
    assert all(
        order["id"] != order_id
        for order in client.get("/orders").json()
    )


def test_delete_missing_order_returns_404(client: TestClient) -> None:
    response = client.delete("/orders/999")

    assert response.status_code == 404
