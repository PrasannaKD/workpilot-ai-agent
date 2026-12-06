from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_home():

    response = client.get("/")

    assert response.status_code == 200

    data = response.json()

    assert data["application"] == "WorkPilot AI"
    assert data["status"] == "running"


def test_health_check():

    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"
    assert data["service"] == "WorkPilot AI"
    assert "timestamp" in data


def test_readiness_check():

    response = client.get("/ready")

    assert response.status_code == 200

    assert response.json()["status"] == "ready"


def test_invalid_endpoint():

    response = client.get("/invalid-endpoint")

    assert response.status_code == 404