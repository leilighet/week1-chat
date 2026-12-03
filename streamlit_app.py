import streamlit as st
import httpx
import uuid

# 1. 页面基础配置（Web 标题和图标）
st.set_page_config(page_title="老兵 AI 助手", page_icon="🤖")
st.title("🤖 老兵 AI 助手")
st.caption("基于 FastAPI + Streamlit + DeepSeek 构建")

# 2. 初始化前端状态（类似前端的 Store）
# 如果浏览器是新开的，生成一个唯一会话 ID
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

# 保存界面上要显示的对话历史
if "messages" not in st.session_state:
    st.session_state.messages = []

# 3. 每次页面刷新，都把历史消息渲染出来
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# 4. 底部输入框接收用户输入
if prompt := st.chat_input("请输入你的问题..."):
    # 先把用户的话显示在界面上
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 5. 发送 HTTP 请求给咱们昨天写的 FastAPI 后端
    with st.chat_message("assistant"):
        with st.spinner("思考中..."):
            try:
                # 注意：这里需要用到 httpx 的 stream 模式
                with httpx.stream(
                    "POST",
                    "http://127.0.0.1:8000/chat_stream",
                    json={"session_id": st.session_state.session_id, "message": prompt},
                    timeout=60.0
                ) as response:
                    response.raise_for_status()
                    
                    # 用 st.write_stream 接收生成器，实现打字机效果
                    # 定义一个生成器给 st 用来逐字显示
                    def iter_content():
                        for chunk in response.iter_text():
                            yield chunk
                    reply = st.write_stream(iter_content())
                # 把完整回复存入前端历史
                st.session_state.messages.append({"role": "assistant", "content": reply})
            except Exception as e:
                st.error(f"❌ 请求后端失败，请确认 FastAPI 正在运行。错误信息: {e}")