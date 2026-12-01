from app.llm_client import chat_with_model

history = [{"role": "system", "content": "你是一个精通 .NET 和 Java 的资深架构师，回答简洁专业。"}]
i = 0
while i<10:
    try:
        i += 1
        user_input = input("用户输入: ")
        if user_input.lower().strip() in ["exit", "quit"]:
            break
        history.append({"role": "user", "content": user_input})
        response = chat_with_model(history)
        print(f"LLM响应: {response}")
        history.append({"role": "assistant", "content": response})
    except Exception as e:
        history.pop()
        print(f"发生错误: {e}")


