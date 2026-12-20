from fastapi.testclient import TestClient
from user_service.app.main import app


client = TestClient(app)


def test_health_check():
    response = client.get("/api/health")

    assert response.status_code == 200

    data = response.json()

    assert data["service"] == "user-service"
    assert data["status"] == "OK"


def test_database_health_check():
    response = client.get("/api/health/database")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "OK"
    assert data["database"] == "connected"
