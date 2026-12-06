import os
import json
import httpx
from httpx_sse import aconnect_sse
from dotenv import load_dotenv
from tenacity import retry, stop_after_attempt, wait_exponential

from app.prompts import EXTRACTION_SYSTEM_PROMPT
from app.schemas import UserInfo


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


async def chat_stream(messages: list[dict]):
    """异步生成器，逐步 yield 模型的文本块"""
    async with httpx.AsyncClient(timeout=60) as client:
        async with aconnect_sse(
            client, "POST",
            "https://api.deepseek.com/chat/completions",
            headers={
                "Authorization": f"Bearer {os.getenv('DEEPSEEK_API_KEY')}",
                "Content-Type": "application/json",
            },
            json={
                "model": "deepseek-chat",
                "messages": messages,
                "stream": True
            }
        ) as event_source:
            event_source.response.raise_for_status()
            async for sse in event_source.aiter_sse():
                if sse.data == "[DONE]":
                    break
                data = json.loads(sse.data)
                content = data["choices"][0].get("delta", {}).get("content", "")
                if content:
                    yield content

def extract_user_info(text: str) -> UserInfo:
    print(text)
    messages = [{"role": "system", "content": EXTRACTION_SYSTEM_PROMPT}, {"role": "user", "content": text}]
    result  = chat_with_model(messages)
    result  = result.strip().removeprefix("json").removesuffix("```").strip()
    try:
        user_info = UserInfo.model_validate_json(result)
        return user_info
    except json.JSONDecodeError:
        raise ValueError("无法解析模型返回的 JSON 数据")