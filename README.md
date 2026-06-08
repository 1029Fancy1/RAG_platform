# ServicePilot — 企业智能客服与工单 Agent 系统

> 基于 RAG + Tool Calling + Agent Workflow 的企业级 AI 应用原型

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-green.svg)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-18.x-61DAFB.svg)](https://react.dev/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.x-3178C6.svg)](https://www.typescriptlang.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 项目介绍

ServicePilot 是一个面向企业售后客服、SaaS 客服、内部 IT 支持等场景的智能客服 Agent 原型系统。

它不只是聊天机器人，而是一个结合 **RAG（检索增强生成）**、**Tool Calling（工具调用）**、**工单系统** 和 **自动化 Benchmark 评测** 的企业级 AI 应用项目。

### 核心功能

- 📚 **知识库管理** — PDF/文档上传、自动解析、智能切片
- 🔍 **RAG 问答** — 基于知识库的精准问答，支持引用溯源
- 🎯 **Rerank 精排** — BGE Reranker / Jina Reranker 提升检索精度
- 🤖 **Agent Workflow** — 意图识别 + 可控状态机，多步骤推理
- 🛠️ **Tool Calling** — 自动执行订单查询、工单创建、工单查询等操作
- 🎫 **工单系统** — 完整的工单创建/查询/状态流转
- 📊 **Benchmark 评测** — Recall@K、MRR、Tool Accuracy、Intent Accuracy
- 🐳 **Docker 部署** — docker-compose 一键启动全栈服务
- 📈 **运营看板** — ECharts 可视化对话量、工单效率等运营指标

---

## 技术栈

| 层级 | 技术 |
|---|---|
| **前端** | React 18 + TypeScript + Vite + Ant Design + Zustand + ECharts |
| **后端** | Python 3.11+ / FastAPI / Pydantic v2 / SQLAlchemy 2.x |
| **数据库** | PostgreSQL 16 + Chroma（向量库） |
| **AI** | LangChain / LangGraph / DeepSeek API / BGE Embedding / BGE Reranker |
| **工程化** | Docker Compose / Alembic / pytest / ruff / 结构化日志 |

---

## 系统架构

```text
Frontend (React + Ant Design)
    ↕ HTTP/JSON
Backend (FastAPI)
    ├── API Layer      — 路由、参数校验、响应格式化
    ├── Service Layer  — 业务逻辑编排
    ├── Repository     — 数据访问层
    └── AI Layer       — LLM / Embedding / Reranker / RAG / Agent / Tools
    ↕
Data Layer
    ├── PostgreSQL     — 用户、对话、工单、文档、评测数据
    └── Chroma         — 文档向量存储
```

完整架构设计见 [结构.md](./结构.md)。

---

## 快速启动

### 前置条件

- Python 3.11+
- Node.js 20+
- Docker & Docker Compose
- DeepSeek API Key（或其他兼容 OpenAI API 的 Key）

### 1. 克隆项目

```bash
git clone <repo-url>
cd servicepilot
```

### 2. 配置环境变量

```bash
cp .env.example .env
# 编辑 .env 填入你的 API Key
```

### 3. Docker Compose 一键启动

```bash
docker-compose up -d
```

启动后访问：

| 服务 | 地址 |
|---|---|
| 前端 | http://localhost:5173 |
| 后端 API | http://localhost:8000 |
| API 文档 (Swagger) | http://localhost:8000/docs |
| PostgreSQL | localhost:5432 |

### 4. 本地开发启动

**后端：**

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -e .
alembic upgrade head
uvicorn app.main:app --reload --port 8000
```

**前端：**

```bash
cd frontend
npm install
npm run dev
```

---

## 环境变量说明

| 变量名 | 说明 | 默认值 |
|---|---|---|
| `DATABASE_URL` | PostgreSQL 连接串 | `postgresql://postgres:postgres@localhost:5432/servicepilot` |
| `DEEPSEEK_API_KEY` | DeepSeek API Key | - |
| `DEEPSEEK_BASE_URL` | DeepSeek API 地址 | `https://api.deepseek.com` |
| `MODEL_NAME` | 默认模型 | `deepseek-chat` |
| `EMBEDDING_API_URL` | Embedding API 地址 | - |
| `EMBEDDING_MODEL` | Embedding 模型名 | `BAAI/bge-large-zh-v1.5` |
| `RERANKER_API_URL` | Reranker API 地址 | - |
| `CHROMA_PERSIST_DIR` | Chroma 数据目录 | `./chroma_data` |
| `UPLOAD_DIR` | 文件上传目录 | `./uploads` |
| `FRONTEND_URL` | 前端地址（CORS） | `http://localhost:5173` |
| `LOG_LEVEL` | 日志级别 | `INFO` |

---

## API 列表

### Chat
| 方法 | 路径 | 说明 |
|---|---|---|
| POST | `/api/v1/chat` | 发送消息 |
| GET | `/api/v1/chat/conversations` | 对话列表 |
| GET | `/api/v1/chat/conversations/{id}` | 对话详情 |

### Documents
| 方法 | 路径 | 说明 |
|---|---|---|
| POST | `/api/v1/documents/upload` | 上传文档 |
| GET | `/api/v1/documents` | 文档列表 |
| GET | `/api/v1/documents/{id}` | 文档详情 |
| DELETE | `/api/v1/documents/{id}` | 删除文档 |

### Tickets
| 方法 | 路径 | 说明 |
|---|---|---|
| POST | `/api/v1/tickets` | 创建工单 |
| GET | `/api/v1/tickets` | 工单列表 |
| GET | `/api/v1/tickets/{id}` | 工单详情 |
| PATCH | `/api/v1/tickets/{id}` | 更新工单 |

### Orders
| 方法 | 路径 | 说明 |
|---|---|---|
| GET | `/api/v1/orders/{order_id}` | 查询订单 |

### Benchmark
| 方法 | 路径 | 说明 |
|---|---|---|
| POST | `/api/v1/benchmark/run` | 触发评测 |
| GET | `/api/v1/benchmark/results` | 评测结果列表 |

---

## RAG Pipeline

```text
用户问题 → Query Preprocess → Vector Retrieve → Rerank
→ Context Build → Prompt Build → LLM Generate → Source Citation → 保存历史
```

详细设计见 [结构.md](./结构.md#四rag-pipeline-设计)。

---

## Agent Workflow

```text
Start → Input Validation → Intent Classification → Route by Intent
→ Tool Execution / RAG → Response Format → Save Trace → End
```

5 种意图：`knowledge_qa` / `order_lookup` / `ticket_create` / `ticket_lookup` / `fallback`

详细设计见 [结构.md](./结构.md#五agent-workflow-设计)。

---

## Benchmark

评测指标：

| 指标 | 说明 |
|---|---|
| Recall@K | 检索召回率（K=5, 10） |
| MRR | 平均倒数排名 |
| Tool Selection Accuracy | 工具选择准确率 |
| Intent Accuracy | 意图分类准确率 |
| Average Latency | 平均响应延迟 |

运行方式：

```bash
cd benchmark
python run_benchmark.py --dataset rag_qa --k 10
```

---

## 开发路线图

| 版本 | 时间 | 核心目标 |
|---|---|---|
| v0.1 MVP | Day 1–7 | 项目骨架 + 基础 RAG + Chat API |
| v0.2 工程化 | Day 8–11 | 完整 DB + 测试 + 日志 + 异常处理 |
| v0.3 RAG 优化 | Day 12–16 | Rerank + 混合检索 + 引用溯源 |
| v0.4 Agent | Day 17–20 | Tool Calling + Agent Workflow + 意图识别 |
| v0.5 工作台 | Day 21–24 | 客服工作台 + 运营看板 |
| v1.0 发布 | Day 25–28 | Docker 部署 + 完善文档 + 测试 |

完整计划见 [plan.md](./plan.md)。

---

## 项目结构

```text
servicepilot/
├── backend/          # FastAPI 后端
├── frontend/         # React 前端
├── benchmark/        # 评测脚本和数据集
├── docs/             # 详细设计文档
├── plan.md           # 28 天开发计划
├── 结构.md           # 架构与技术设计
├── problem.md        # 问题记录
├── docker-compose.yml
└── README.md
```

---

## 当前版本状态

- **版本：** v0.1 MVP（初始化中）
- **状态：** 🚧 项目骨架搭建中
- **目标：** Day 7 完成 MVP 可演示版本

---

## 许可证

MIT License

---

## 项目简历描述

```
ServicePilot：企业智能客服与工单 Agent 系统

基于 FastAPI + React + LangChain/LangGraph 构建企业级智能客服 Agent 原型系统，
支持知识库 RAG 问答、Rerank 精排、Tool Calling、订单查询、工单创建与自动化 Benchmark。

项目亮点：
- 设计并实现前后端分离架构，后端采用 FastAPI 分层架构，前端采用 React + Ant Design。
- 构建 RAG Pipeline，支持 PDF 解析、文本切片、Embedding、向量检索、Rerank 和引用溯源。
- 使用 Tool Calling 实现订单查询、工单创建、工单状态查询等业务工具。
- 使用状态机 / LangGraph 设计可控 Agent Workflow，提升工具调用稳定性。
- 自建 Benchmark 数据集，评估 Recall@K、MRR、Intent Accuracy、Tool Accuracy 和平均延迟。
- 设计 problem.md 问题记录机制，持续沉淀 Bug 排查和修复经验。
```
