from fastapi.testclient import TestClient
from app.main import app

client=TestClient(app)

def test_chat_success():
    response = client.post("/chat", json={"session_id": "pytest_user", "message": "1+1等于几？"})
    assert response.status_code == 200
    assert "reply" in response.json()
    assert len(response.json()["reply"]) > 0

def test_chat_missing_field():
    response = client.post("/chat", json={"session_id": "error_user"})
    assert response.status_code == 422  # Unprocessable Entity due to missing 'message' field
    