from fastapi.testclient import TestClient
from app.main import app
from app.llm_client import chat_with_model


# client=TestClient(app)

# def test_chat_success():
#     response = client.post("/chat", json={"session_id": "pytest_user", "message": "1+1等于几？"})
#     assert response.status_code == 200
#     assert "reply" in response.json()
#     assert len(response.json()["reply"]) > 0

# def test_chat_missing_field():
#     response = client.post("/chat", json={"session_id": "error_user"})
#     assert response.status_code == 422  # Unprocessable Entity due to missing 'message' field

def test_chat_json_natve():
    prompt = "请从这段话里提取人名和职业，输出JSON格式：我叫李四，我是一名后端程序员。"
    chat_with_model([{"role": "user", "content": prompt}])