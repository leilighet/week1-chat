import asyncio
import json
import os
import httpx
from httpx_sse import aconnect_sse
from dotenv import load_dotenv

load_dotenv()

async def stream_chat():
    print("模型回复：", end="", flush=True)
    
    try:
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
                    "messages": [{"role": "user", "content": "请用300字左右介绍一下你自己"}],
                    "stream": True, # 关键：开启流式
                },
            ) as event_source:
                # 检查请求是否成功
                event_source.response.raise_for_status()
                
                async for sse in event_source.aiter_sse():
                    if sse.data == "[DONE]":
                        break
                    
                    data = json.loads(sse.data)
                    delta = data["choices"][0].get("delta", {})
                    content = delta.get("content", "")
                    
                    if content:
                        print(content, end="", flush=True)
                        
        print("\n\n[流式输出结束]")
        
    except httpx.HTTPStatusError as e:
        print(f"\n❌ 请求失败: {e.response.status_code}")
        print(e.response.text)
    except Exception as e:
        print(f"\n❌ 发生错误: {e}")

if __name__ == "__main__":
    asyncio.run(stream_chat())