from app.llm_client import chat_with_model

prompt = "请从这段话里提取人名和职业，输出JSON格式：我叫李四，我是一名后端程序员。"
content = chat_with_model([{"role": "user", "content": prompt}])
print(content)
