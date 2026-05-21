"""Basic test for video service."""
import pytest
from fastapi.testclient import TestClient
from services.video_service.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}