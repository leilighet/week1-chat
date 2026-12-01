import os
import json
import httpx
from dotenv import load_dotenv
from tenacity import retry, stop_after_attempt, wait_exponential


load_dotenv()

@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=10),reraise=True)
def chat_with_model(message:list[dict])->str:
    resp = httpx.post(
        "https://api.deepseek.com/chat/completions",
        headers={
            "Authorization": f"Bearer {os.getenv('DEEPSEEK_API_KEY')}",
            "Content-Type": "application/json",
        },
        json={
            "model": "deepseek-chat",
            "messages": message,
        },
        timeout=30,
    )

    resp.raise_for_status()

    data = resp.json()

    if "error" in data:
        raise Exception(f"模型返回错误: {data['error']}")

    content = data.get("choices",[{}])[0].get("message",{}).get("content","")
    return content