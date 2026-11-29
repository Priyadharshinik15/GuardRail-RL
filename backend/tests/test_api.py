
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root():

    response = client.get("/")

    assert response.status_code == 200

    data = response.json()

    assert data["application"] == "GuardRail-RL"


def test_health():

    response = client.get("/api/health/")

    assert response.status_code == 200

    assert response.json()["status"] == "healthy"


def test_dashboard():

    response = client.get("/api/dashboard/overview")

    assert response.status_code == 200

    data = response.json()

    assert "total_agents" in data
    assert "attacks_detected" in data
    assert "blocked_actions" in data


def test_create_and_get_agent():

    response = client.post(
        "/api/agents/",
        json={
            "name": "Test Agent",
            "description": "GuardRail test agent"
        }
    )

    assert response.status_code == 201

    agent = response.json()

    assert agent["name"] == "Test Agent"

    get_response = client.get(
        f"/api/agents/{agent['id']}"
    )

    assert get_response.status_code == 200

    assert get_response.json()["id"] == agent["id"]
