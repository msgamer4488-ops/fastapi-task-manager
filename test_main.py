"""
test_main.py
------------
Basic pytest tests — register, login aur task CRUD flow ko test karta hai.

Run karne ke liye:
    pytest -v
"""

import os
import pytest
from fastapi.testclient import TestClient

# Test ke liye ek alag database use karo taaki real data affect na ho
os.environ["SECRET_KEY"] = "test-secret-key"

from main import app  # noqa: E402

client = TestClient(app)


@pytest.fixture(scope="module")
def auth_token():
    client.post("/register", json={"username": "testuser1", "password": "testpass123"})
    resp = client.post(
        "/token", data={"username": "testuser1", "password": "testpass123"}
    )
    assert resp.status_code == 200
    return resp.json()["access_token"]


def test_health_check():
    resp = client.get("/")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"


def test_register_duplicate_user(auth_token):
    resp = client.post("/register", json={"username": "testuser1", "password": "testpass123"})
    assert resp.status_code == 400


def test_login_wrong_password():
    resp = client.post("/token", data={"username": "testuser1", "password": "wrongpass"})
    assert resp.status_code == 401


def test_create_and_get_task(auth_token):
    headers = {"Authorization": f"Bearer {auth_token}"}
    resp = client.post(
        "/tasks", json={"title": "Learn FastAPI", "description": "Build a demo API"}, headers=headers
    )
    assert resp.status_code == 201
    task_id = resp.json()["id"]

    resp = client.get(f"/tasks/{task_id}", headers=headers)
    assert resp.status_code == 200
    assert resp.json()["title"] == "Learn FastAPI"


def test_unauthorized_access():
    resp = client.get("/tasks")
    assert resp.status_code == 401
