# 老兵 AI 助手 (Week 1 实战)

基于 FastAPI + Streamlit + DeepSeek 构建的企业级全双工聊天与信息抽取应用。
本项目为个人 AI 转型第一周实战产出，涵盖大模型 API 交互、多轮上下文管理、流式输出及结构化数据抽取。

## 🛠️ 技术栈
- **后端**：Python 3.14, FastAPI, Uvicorn, Pydantic (用于强类型校验)
- **前端**：Streamlit (极简 Python 前端)
- **核心库**：httpx (网络请求), httpx-sse (流式解析), tenacity (重试兜底), pytest (单元测试)
- **包管理**：uv (极速依赖管理)

## ✨ 核心特性
- [x] **多轮对话与上下文隔离**：基于 `session_id` 维护用户独立的 `history` 会话历史，支持多用户并发。
- [x] **全链路流式输出 (SSE)**：后端基于 `StreamingResponse`，前端基于 `st.write_stream`，实现打字机般的丝滑体验。
- [x] **结构化数据抽取**：基于 System Prompt + Few-Shot + Pydantic 强校验，将非结构化文本精准转换为标准 JSON 对象。
- [x] **高可用设计**：集成指数退避重试（Tenacity），处理 401/402/422 等异常，断网防崩溃。

## 🚀 快速启动

### 1. 环境准备
确保已安装 [uv](https://docs.astral.sh/uv/)。
```bash
# 同步依赖
uv sync

### 2. 配置环境变量
复制 .env.example 为 .env，并填入你的 DeepSeek API Key：
DEEPSEEK_API_KEY=sk-xxxxxxxxxxxxxxxxx

### 3. 启动后端服务 (终端 1)
bash
uv run uvicorn app.main:app --reload
访问 API 文档：http://127.0.0.1:8000/docs

### 4. 启动前端界面 (终端 2)
bash
uv run streamlit run streamlit_app.py
访问聊天界面：http://localhost:8501

### 🧪 运行测试
bash
uv run pytest

### 踩坑记录 (持续更新)
HTTP 402 (余额不足)：DeepSeek 需要充值才能跑通。

HTTP 422 (参数校验)：发现直接复用 ChatRequest 会导致字段缺失，后拆分为 ExtractRequest，遵循单一职责原则。

uv 构建失败：pyproject.toml 默认打包配置与当前目录结构冲突，移除 [build-system] 解决。

Pytest 收集不到测试：测试文件和函数名必须以 test_ 开头。