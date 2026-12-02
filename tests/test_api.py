from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_root():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "ATLAS API is running"
    }


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_execute_command():
    response = client.post(
        "/commands",
        json={"command": "olá"}
    )

    assert response.status_code == 200
    assert response.json()["response"] == "Olá! Como posso ajudar?"


def test_invalid_command():
    response = client.post("/commands", json={})

    assert response.status_code == 422