from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from app.llm_client import chat_with_model

app = FastAPI(title="老兵 AI 助手 API")

sessions = {}

class ChatRequest(BaseModel):
    session_id: str
    message: str

class ChatResponse(BaseModel):
    reply: str

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    if request.session_id not in sessions:
        sessions[request.session_id] = [
            {"role": "system", "content": "你是一个精通.NET和JAVA的资深架构师，回答简洁专业。"}
        ]
    history = sessions[request.session_id]
    history.append({"role": "user", "content": request.message})

    try:
        reply = chat_with_model(history)
        history.append({"role": "assistant", "content": reply})
        return {"reply": reply}
    except Exception as e:
        history.pop()
        raise HTTPException(status_code=500, detail=str(e))
