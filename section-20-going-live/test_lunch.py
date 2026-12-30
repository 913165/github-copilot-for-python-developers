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
