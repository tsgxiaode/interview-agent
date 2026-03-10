# InterviewAgent — AI 模拟面试官

> 基于 LangGraph 多 Agent 架构的 AI 模拟面试系统。上传简历 + 输入目标岗位，系统自动生成面试题、主持多轮对话，最终输出评分报告与改进建议。

---

## ✨ 功能特性

- **智能简历解析** — 支持 PDF / DOCX / TXT / MD，LLM 自动提取结构化信息
- **双模式 JD 处理** — 可粘贴完整 JD，也可仅输入岗位名称（Agent 自动生成岗位要求）
- **简历-岗位匹配分析** — 自动识别匹配技能、薄弱点、面试重点
- **定制化题库生成** — 按 5 个阶段生成 10-15 道面试题（自我介绍→技术→项目→场景→开放）
- **真实面试对话** — 面试官 Agent 根据回答质量决定追问 or 进入下一题，SSE 流式输出
- **详细评估报告** — 综合评分 + 5 维度雷达图 + 逐题点评 + 学习计划，支持导出 Markdown

---

## 🛠 技术栈

| 层级 | 技术 |
|------|------|
| 前端 | Vue 3 + TypeScript + Pinia + Vue Router + Vite |
| 后端 | Python FastAPI（异步，SSE 支持） |
| Agent 框架 | LangGraph + LangChain |
| 大模型 | Ollama 本地模型（`qwen2.5:7b`） |
| 向量库 | ChromaDB + nomic-embed-text |
| 通信 | SSE（fetch + ReadableStream，非 EventSource） |

---

## 🚀 快速开始

### 前置条件

1. 安装 [Ollama](https://ollama.com) 并下载所需模型：
   ```bash
   ollama pull qwen2.5:7b
   ollama pull nomic-embed-text
   ```

2. 安装 Python 3.11+ 和 Node.js 18+

---

### 1. 启动 Ollama

```bash
ollama serve
```

---

### 2. 启动后端

```bash
cd backend

# 创建虚拟环境
python -m venv venv

# 激活（Windows）
./venv/Scripts/activate
# 激活（Mac/Linux）
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 启动（开发模式，支持热重载）
uvicorn main:app --port 8000 --reload
```

后端运行在 `http://localhost:8000`，可访问 `http://localhost:8000/docs` 查看 API 文档。

---

### 3. 启动前端

```bash
cd frontend

# 安装依赖
npm install

# 开发模式启动
npm run dev
```

前端运行在 `http://localhost:5173`

---

### 4. 开始使用

1. 打开 `http://localhost:5173`
2. 点击「开始模拟面试」
3. 上传简历（PDF / DOCX / TXT / MD）
4. 填写目标岗位名称（公司名和 JD 可选）
5. 点击「开始面试」等待 AI 准备（约 1-2 分钟）
6. 进行多轮面试对话
7. 面试结束后查看详细评估报告

---

## 📁 项目结构

```
interview-agent/
├── backend/
│   ├── main.py                  # FastAPI 入口
│   ├── config.py                # 全局配置
│   ├── requirements.txt
│   ├── models/
│   │   └── schemas.py           # Pydantic 数据模型
│   ├── services/
│   │   ├── file_service.py      # 文件上传与文本提取
│   │   └── vector_service.py    # ChromaDB 向量化
│   ├── agents/
│   │   ├── resume_agent.py      # 简历解析 Agent
│   │   ├── jd_agent.py          # JD 解析/生成 Agent
│   │   ├── match_agent.py       # 匹配分析 Agent
│   │   ├── question_agent.py    # 题目生成 Agent
│   │   ├── interviewer_agent.py # 面试官对话 Agent
│   │   ├── evaluator_agent.py   # 回答评估 Agent
│   │   └── report_agent.py      # 报告生成 Agent
│   ├── graph/
│   │   ├── setup_graph.py       # 面试准备 LangGraph 工作流
│   │   └── interview_graph.py   # 面试对话 LangGraph 工作流
│   └── routers/
│       ├── resume.py
│       ├── interview.py
│       └── report.py
│
└── frontend/
    └── src/
        ├── views/
        │   ├── Home.vue          # 首页
        │   ├── Setup.vue         # 面试准备页
        │   ├── Interview.vue     # 面试对话页
        │   ├── Report.vue        # 评估报告页
        │   └── History.vue       # 历史记录页
        ├── composables/
        │   ├── useSSE.ts         # SSE 流式通信 Hook
        │   └── useTimer.ts       # 计时器 Hook
        └── stores/
            └── interview.ts      # Pinia 全局状态
```

---

## 🔧 配置说明

编辑 `backend/config.py` 可修改模型和路径配置：

```python
OLLAMA_BASE_URL = "http://localhost:11434"
LLM_MODEL = "qwen2.5:7b"        # 可替换为其他 Ollama 模型
EMBEDDING_MODEL = "nomic-embed-text"
CHROMA_DIR = "./vectorstore"
UPLOAD_DIR = "./uploads"
```

---

## 📝 注意事项

- 面试会话数据存储在内存中，重启后端后会话将丢失（有意设计，保持简单）
- CPU 推理速度较慢，建议有 GPU 的机器使用，或替换为 OpenAI API
- 所有 LLM 调用均有 JSON 解析重试机制和兜底逻辑，确保流程稳定

---

## 📄 License

MIT
