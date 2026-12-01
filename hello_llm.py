import os
import json
import httpx
from dotenv import load_dotenv


load_dotenv()
try:
    resp = httpx.post(
        "https://api.deepseek.com/chat/completions",
        headers={
            "Authorization": f"Bearer {os.getenv('DEEPSEEK_API_KEY')}",
            "Content-Type": "application/json",
        },
        json={
            "model": "deepseek-chat",
            "messages": [{"role": "user", "content": "用一句话解释什么是RAG"}],
        },
        timeout=30,
    )

    resp.raise_for_status()

    data = resp.json()

    content = data.get("choices",[{}])[0].get("message",{}).get("content","")
    print('模型回复：')
    print(content)
except httpx.HTTPStatusError as e:
    print(f"X请求失败，HTTP状态码：{e.response.status_code}")
    print("错误详情：",json.dumps(e.response.json(),ensure_ascii=False,indent=2))
except Exception as e:
    print(f"X发生位置错误：{e}")

