from fastapi import FastAPI,HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from app.llm_client import chat_with_model,chat_stream,extract_user_info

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

@app.post("/chat_stream")
async def chat_stream_endpoint(request: ChatRequest):
    # 1. 同样处理 session history
    if request.session_id not in sessions:
        sessions[request.session_id] = [{"role": "system", "content": "你是一个精通.NET和JAVA的资深架构师，回答简洁专业。"}]
    history = sessions[request.session_id]
    history.append({"role": "user", "content": request.message})
    
    # 2. 定义内部生成器：一边 yield 给前端，一边把完整结果存进历史
    async def generate():
        full_reply = ""
        try:
            async for chunk in chat_stream(history):
                full_reply += chunk
                yield chunk
            # 生成结束后，存入历史
            history.append({"role": "assistant", "content": full_reply})
        except Exception as e:
            yield f"\n[发生错误: {e}]"
            history.pop() # 出错弹掉输入

    return StreamingResponse(generate(), media_type="text/event-stream")

@app.post("/extract")
def extract(request: ChatRequest):
    return extract_user_info(request.message)