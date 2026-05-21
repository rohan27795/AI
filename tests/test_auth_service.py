"""Basic test for auth service."""
import pytest
from fastapi.testclient import TestClient
from services.auth_service.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_invalid_login():
    response = client.post(
        "/token",
        data={"username": "invalid", "password": "invalid"},
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )
    assert response.status_code == 401


def test_valid_login():
    response = client.post(
        "/token",
        data={"username": "admin", "password": "password"},
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )
    assert response.status_code == 200
    assert "access_token" in response.json()