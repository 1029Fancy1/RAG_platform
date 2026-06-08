# ServicePilot 开发计划

> 企业智能客服与工单 Agent 系统 — 28 天开发路线图

---

## 一、总体时间线

| 版本 | 时间 | 核心目标 | 主要交付物 |
|---|---|---|---|
| v0.1 MVP | Day 1–7 | 项目骨架 + 基础 RAG + 基础 Chat | FastAPI 可启动、React 可启动、PDF 上传、文档切片、向量检索、基础问答、RAG API、Chat API |
| v0.2 工程化增强 | Day 8–11 | 数据库完整、错误处理、测试、日志 | 完整 DB schema、Alembic 迁移、pytest 基础测试、结构化日志、全局异常处理 |
| v0.3 RAG 效果优化 | Day 12–16 | Rerank、混合检索、引用溯源、BM25 | BGE Reranker 集成、混合检索、引用来源高亮、Benchmark 数据集扩充 |
| v0.4 Agent 稳定性增强 | Day 17–20 | Tool Calling、Agent Workflow、意图识别 | 完整 Agent 状态机/LangGraph、5 个工具实现、意图识别准确率 > 85%、Trace 记录 |
| v0.5 客服工作台与运营分析 | Day 21–24 | 客服工作台、工单管理、运营看板 | 工单 CRUD、客服工作台页面、ECharts 看板、订单 Mock 查询 |
| v1.0 部署、文档、测试与展示 | Day 25–28 | Docker 部署、文档完善、压测、展示准备 | docker-compose 一键启动、完整 README、API 文档、Benchmark 报告、演示视频脚本 |

---

## 二、每日开发计划

### Day 1（第 1 天）— 项目初始化 + 文档创建

**当天目标：**
完成项目骨架和全部设计文档，确保对整体架构有清晰认识。

**当天任务：**
1. 创建项目根目录结构
2. 编写 `plan.md`（本文件）
3. 编写 `结构.md`（架构与技术选型文档）
4. 编写 `problem.md`（问题记录模板）
5. 编写 `README.md`
6. 创建 `.gitignore`
7. 创建 `docker-compose.yml` 骨架

**你需要手敲的核心代码：**
- 无（Day 1 全部为文档和骨架生成）

**Claude Code 负责生成的内容：**
- 全部文档和目录结构
- `.gitignore`
- `docker-compose.yml` 模板

**当天验收标准：**
- [x] 项目根目录存在 `plan.md`、`结构.md`、`problem.md`、`README.md`
- [x] 目录结构清晰可见
- [x] `.gitignore` 覆盖 Python / Node / IDE / 环境变量文件
- [x] `docker-compose.yml` 定义好各服务

**当天产出文件或模块：**
- `plan.md`、`结构.md`、`problem.md`、`README.md`、`.gitignore`、`docker-compose.yml`

---

### Day 2（第 2 天）— 后端骨架搭建

**当天目标：**
FastAPI 项目可以启动，数据库连接正常，API 路由注册完成。

**当天任务：**
1. 初始化 `backend/` 目录
2. 创建 FastAPI 入口 `main.py`
3. 配置 CORS
4. 创建 `settings.py`（从 `.env` 读取配置）
5. 创建数据库连接 `database.py`
6. 创建 SQLAlchemy Base 和 session 管理
7. 创建所有 API 路由文件（空壳 + TODO）
8. 安装 Python 依赖（`pyproject.toml` 或 `requirements.txt`）

**你需要手敲的核心代码：**
- 无（Day 2 为骨架搭建）

**Claude Code 负责生成的内容：**
- FastAPI 入口、CORS、settings、database 连接
- 所有 API router 文件
- `pyproject.toml`

**当天验收标准：**
- [x] `uvicorn app.main:app --reload` 可以启动
- [x] `GET /health` 返回 200
- [x] 数据库连接配置正确（即使 PostgreSQL 暂未启动也不会崩溃）
- [x] Swagger UI（`/docs`）可见所有 API 路由

**当天产出文件或模块：**
- `backend/app/main.py`、`backend/app/core/`、`backend/app/db/`、`backend/app/api/`
- `backend/pyproject.toml`

---

### Day 3（第 3 天）— 数据库 Models + Schemas + Alembic

**当天目标：**
完成所有数据库表定义、Pydantic schemas、Alembic 初始迁移。

**当天任务：**
1. 创建所有 SQLAlchemy models
2. 创建所有 Pydantic v2 schemas
3. 初始化 Alembic 并生成初始迁移
4. 创建基础 Repository 层

**你需要手敲的核心代码：**
- 无（Day 3 为数据层搭建）

**Claude Code 负责生成的内容：**
- 全部 models（users, conversations, messages, documents, document_chunks, tickets, orders_mock, agent_traces, benchmark_runs, benchmark_results）
- 全部 schemas
- Alembic 配置
- Repository 基础 CRUD

**当天验收标准：**
- [x] `alembic upgrade head` 可以创建所有表
- [x] 所有 model 关系正确（外键、索引）
- [x] Pydantic schemas 覆盖所有 API 的请求/响应模型

**当天产出文件或模块：**
- `backend/app/models/`、`backend/app/schemas/`、`backend/app/repositories/`
- `backend/alembic/`

---

### Day 4（第 4 天）— 后端 Service 层 + Chat/Document API

**当天目标：**
Service 层搭建完成，Chat API 和 Document API 可以调用（RAG 部分留 TODO）。

**当天任务：**
1. 创建 ChatService（对话管理、消息存储）
2. 创建 DocumentService（PDF 解析、文档存储）
3. 实现 `/api/v1/chat` 基础接口（先返回占位回复）
4. 实现 `/api/v1/documents/upload` 和 `GET /api/v1/documents`

**你需要手敲的核心代码：**
- `DocumentService.parse_pdf` 中的 PyMuPDF 解析逻辑
- `DocumentService.chunk_document` 中的文本切片逻辑

**Claude Code 负责生成的内容：**
- ChatService 骨架
- DocumentService 骨架（解析和切片留 TODO）
- Chat API / Document API 路由实现
- PDF 文件存储逻辑

**当天验收标准：**
- [x] `POST /api/v1/chat` 可以接收消息并返回占位回复
- [x] `POST /api/v1/documents/upload` 可以上传 PDF 并保存
- [x] `GET /api/v1/documents` 可以列出已上传文档
- [x] PDF 解析和切片函数存在（即使内部是 TODO）

**当天产出文件或模块：**
- `backend/app/services/chat_service.py`
- `backend/app/services/document_service.py`
- `backend/app/api/v1/chat.py`、`documents.py`

---

### Day 5（第 5 天）— AI 层目录 + Embedding + Vector Store

**当天目标：**
AI 层目录搭建完成，Embedding 和 Vector Store 接口定义好。

**当天任务：**
1. 创建 `backend/app/ai/` 完整目录结构
2. 创建 LLM Provider 抽象类
3. 创建 Embedding Provider 抽象类
4. 创建 Vector Store 封装
5. 实现 Chroma 初始化和管理
6. 实现 Embedding 调用（调用 BGE 或 API）

**你需要手敲的核心代码：**
- `EmbeddingProvider.embed_texts` — 调用 BGE API 获取向量
- `EmbeddingProvider.embed_query` — 单条查询向量化
- `VectorStore.add_chunks` — 将文档块存入 Chroma
- `VectorStore.similarity_search` — 相似度检索

**Claude Code 负责生成的内容：**
- AI 目录结构
- LLM/Embedding Provider 抽象类
- Chroma 初始化配置
- Vector Store 封装骨架（核心方法留 TODO）

**当天验收标准：**
- [x] `backend/app/ai/` 目录结构完整
- [x] LLM Provider 接口定义清晰
- [x] Embedding Provider 接口定义清晰
- [x] Chroma 客户端可以初始化

**当天产出文件或模块：**
- `backend/app/ai/llms/`、`embeddings/`、`rerankers/`、`rag/`、`agents/`、`tools/`

---

### Day 6（第 6 天）— RAG Pipeline + Reranker 留白

**当天目标：**
RAG Pipeline 骨架搭建，Reranker 留白。

**当天任务：**
1. 创建 `RAGPipeline` 类（方法全部留 TODO）
2. 创建 RAG Prompt 模板文件（prompt 留 TODO）
3. 创建 `BGEReranker` 类（rerank 方法留 TODO）
4. 将 Chat API 与 RAG Pipeline 串联（调用占位）

**你需要手敲的核心代码：**
- `RAGPipeline.retrieve` — 向量检索
- `RAGPipeline.rerank` — 精排
- `RAGPipeline.build_context` — 上下文拼接
- `RAGPipeline.generate_answer` — LLM 生成
- `RAGPipeline.answer_with_rag` — 完整 RAG 流程
- `BGEReranker.rerank` — Rerank 实现
- `RAG_SYSTEM_PROMPT` — RAG 系统提示词
- `INTENT_CLASSIFICATION_PROMPT` — 意图分类提示词
- `ANSWER_WITH_CITATION_PROMPT` — 带引用的回答提示词

**Claude Code 负责生成的内容：**
- `RAGPipeline` 类骨架 + TODO + 注释范例
- `BGEReranker` 类骨架 + TODO + 注释范例
- Prompt 文件骨架 + TODO + 注释范例

**当天验收标准：**
- [x] `RAGPipeline` 类结构完整，所有方法有 TODO + 范例
- [x] `BGEReranker` 类结构完整
- [x] Prompt 模板文件存在
- [x] Chat API 调用 RAG Pipeline（即使返回 NotImplementedError）

**当天产出文件或模块：**
- `backend/app/ai/rag/pipeline.py`（核心留白）
- `backend/app/ai/rag/prompts.py`（核心留白）
- `backend/app/ai/rerankers/bge_reranker.py`（核心留白）

---

### Day 7（第 7 天）— Ticket/Order API + MVP 收尾

**当天目标：**
工单和订单 Mock API 完成，MVP 可以端到端演示。

**当天任务：**
1. 实现 Ticket API（CRUD）
2. 实现 Order Mock API
3. 实现 `/health` 端点
4. 验证所有 MVP API 可调用

**你需要手敲的核心代码：**
- 无（Day 7 为 CRUD 样板代码）

**Claude Code 负责生成的内容：**
- TicketService
- OrderService（Mock 数据）
- Ticket API / Order API 路由
- 种子数据脚本

**当天验收标准（v0.1 完成）：**
- [x] FastAPI 后端可以启动
- [x] 所有 API 端点可访问
- [x] 可以上传 PDF 并解析
- [x] RAG Pipeline 结构完整（即使核心 TODO）
- [x] Ticket CRUD 可用
- [x] Order 查询可用

**当天产出文件或模块：**
- `backend/app/services/ticket_service.py`
- `backend/app/api/v1/tickets.py`、`orders.py`

---

### Day 8（第 8 天）— 前端骨架搭建

**当天目标：**
React + TypeScript + Vite + Ant Design 项目可启动，路由配置完成。

**当天任务：**
1. 初始化 Vite + React + TypeScript 项目
2. 安装 Ant Design、React Router、Axios、Zustand
3. 创建路由配置
4. 创建基础 Layout（侧边栏 + 顶栏）
5. 创建 Axios API client
6. 创建页面空壳

**你需要手敲的核心代码：**
- 无（Day 8 为前端骨架）

**Claude Code 负责生成的内容：**
- Vite 项目初始化
- 路由配置
- Layout 组件
- API client
- 各页面组件（ChatPage、DocumentPage、TicketPage、BenchmarkPage、DashboardPage）

**当天验收标准：**
- [x] `npm run dev` 可以启动前端
- [x] 路由切换正常
- [x] Layout 显示正常

**当天产出文件或模块：**
- `frontend/` 完整目录
- `frontend/src/routes/`、`layouts/`、`pages/`、`api/`、`stores/`

---

### Day 9（第 9 天）— 前端页面对接后端 API

**当天目标：**
ChatPage 和 DocumentPage 可以调用后端 API。

**当天任务：**
1. 完善 ChatPage（消息列表 + 输入框 + 发送）
2. 完善 DocumentPage（上传 + 列表）
3. 创建 Zustand store（chat、document）
4. 前后端联调

**你需要手敲的核心代码：**
- 无（Day 9 为前端 API 对接）

**Claude Code 负责生成的内容：**
- ChatPage 完整实现
- DocumentPage 完整实现
- Zustand stores
- Axios API 封装

**当天验收标准：**
- [x] 前端可以发送消息并显示回复
- [x] 前端可以上传 PDF 并看到文档列表

**当天产出文件或模块：**
- `frontend/src/pages/ChatPage.tsx`
- `frontend/src/pages/DocumentPage.tsx`
- `frontend/src/stores/`

---

### Day 10（第 10 天）— TicketPage + OrderPage + DashboardPage

**当天目标：**
工单页面和订单查询页面完成。

**当天任务：**
1. 完善 TicketPage（创建工单 + 列表 + 详情）
2. 完善 BenchmarkPage
3. 完善 DashboardPage（基础统计）
4. 创建对应的 Zustand stores

**你需要手敲的核心代码：**
- 无（Day 10 为前端页面）

**Claude Code 负责生成的内容：**
- TicketPage 完整实现
- BenchmarkPage
- DashboardPage（基础版）
- 对应 stores

**当天验收标准：**
- [x] 可以创建和查看工单
- [x] 可以查询订单状态
- [x] Benchmark 页面可访问

**当天产出文件或模块：**
- `frontend/src/pages/TicketPage.tsx`
- `frontend/src/pages/BenchmarkPage.tsx`
- `frontend/src/pages/DashboardPage.tsx`

---

### Day 11（第 11 天）— 错误处理 + 日志 + 测试骨架

**当天目标：**
全局异常处理、结构化日志、pytest 基础测试。

**当天任务：**
1. 全局异常处理器
2. 结构化日志配置
3. pytest 基础测试（health、chat、document）
4. 请求日志中间件

**你需要手敲的核心代码：**
- 无（Day 11 为工程质量）

**Claude Code 负责生成的内容：**
- 全局异常处理
- 日志配置
- pytest fixtures 和基础测试
- 中间件

**当天验收标准（v0.2 完成）：**
- [x] 所有异常有统一 JSON 响应
- [x] 请求日志输出到 stdout
- [x] `pytest` 可以运行基础测试
- [x] 前后端联调无 CORS 问题

**当天产出文件或模块：**
- `backend/app/core/exceptions.py`
- `backend/app/core/logging_config.py`
- `backend/tests/`

---

### Day 12（第 12 天）— RAG Pipeline 手敲（检索 + 上下文构建）

**当天目标：**
手敲完成 RAG Pipeline 的检索和上下文构建部分。

**当天任务：**
1. 手敲 `RAGPipeline.retrieve`
2. 手敲 `RAGPipeline.build_context`
3. 手敲 `RAG_SYSTEM_PROMPT`
4. 手敲 `ANSWER_WITH_CITATION_PROMPT`
5. 编写检索相关的 pytest 测试

**你需要手敲的核心代码：**
- `retrieve` — 调用 vector_store.similarity_search_with_score
- `build_context` — 将检索结果拼接为 LLM 上下文
- `RAG_SYSTEM_PROMPT` — 系统提示词
- `ANSWER_WITH_CITATION_PROMPT` — 带引用格式的回答提示词

**Claude Code 负责生成的内容：**
- 检索测试用例
- 测试 fixtures

**当天验收标准：**
- [x] `retrieve` 可以返回带分数的 chunks
- [x] `build_context` 可以拼接出正确格式的上下文
- [x] Prompt 模板变量替换正确

**当天产出文件或模块：**
- 手敲完成 `backend/app/ai/rag/pipeline.py` 部分方法
- 手敲完成 `backend/app/ai/rag/prompts.py`

---

### Day 13（第 13 天）— RAG Pipeline 手敲（生成 + 引用溯源）

**当天目标：**
手敲完成 RAG Pipeline 的 LLM 生成和引用溯源部分。

**当天任务：**
1. 手敲 `RAGPipeline.generate_answer`
2. 手敲 `RAGPipeline.answer_with_rag`（串联全流程）
3. 集成 LLM Provider
4. 验证端到端 RAG 问答

**你需要手敲的核心代码：**
- `generate_answer` — 调用 LLM 生成回答
- `answer_with_rag` — 完整 RAG 流程编排

**Claude Code 负责生成的内容：**
- LLM Provider 的 DeepSeek/Qwen 实现
- 端到端测试

**当天验收标准：**
- [x] 上传 PDF → 提问 → 获得基于文档的回答
- [x] 回答中包含引用来源
- [x] 日志记录每次检索和生成的耗时

**当天产出文件或模块：**
- 手敲完成 `backend/app/ai/rag/pipeline.py`

---

### Day 14（第 14 天）— Reranker 手敲

**当天目标：**
手敲完成 BGE Reranker 的 rerank 方法。

**当天任务：**
1. 手敲 `BGEReranker.rerank`
2. 手敲 `RAGPipeline.rerank`（串联 Reranker）
3. 对比有无 Rerank 的回答质量

**你需要手敲的核心代码：**
- `BGEReranker.rerank` — 调用 BGE Reranker API 精排
- `RAGPipeline.rerank` — 在 Pipeline 中集成 Rerank

**Claude Code 负责生成的内容：**
- Reranker 测试用例
- 对比评测脚本

**当天验收标准：**
- [x] Reranker 可以对候选 chunks 重新打分
- [x] Rerank 后回答质量明显提升

**当天产出文件或模块：**
- 手敲完成 `backend/app/ai/rerankers/bge_reranker.py`

---

### Day 15（第 15 天）— Benchmark 数据集 + Runner 手敲

**当天目标：**
手敲完成 Benchmark Runner 的核心评测逻辑。

**当天任务：**
1. 手敲 `load_dataset`
2. 手敲 `eval_retrieval`
3. 手敲 `calculate_recall_at_k`
4. 手敲 `calculate_mrr`
5. 手敲 `save_report`
6. 扩充 RAG QA 和 Agent Tools 数据集到 30+ 条

**你需要手敲的核心代码：**
- `load_dataset` — 读取 JSONL 测试集
- `eval_retrieval` — 检索评测
- `eval_tool_calling` — 工具调用评测
- `calculate_recall_at_k` — Recall@K 计算
- `calculate_mrr` — MRR 计算
- `save_report` — 保存评测报告

**Claude Code 负责生成的内容：**
- Benchmark 数据集扩充
- 评测报告模板
- Benchmark API 对接

**当天验收标准：**
- [x] `run_benchmark.py` 可以运行并输出评测指标
- [x] Recall@K 和 MRR 计算正确

**当天产出文件或模块：**
- 手敲完成 `benchmark/run_benchmark.py`
- `benchmark/datasets/rag_qa.jsonl`（30+ 条）
- `benchmark/datasets/agent_tools.jsonl`（30+ 条）

---

### Day 16（第 16 天）— RAG 效果优化总结

**当天目标：**
RAG 效果对比、参数调优、问题记录。

**当天任务：**
1. 测试不同 top_k 和 chunk_size 的效果
2. 记录 RAG 相关问题和修复
3. 更新 Benchmark 报告
4. 优化 Prompt 模板

**你需要手敲的核心代码：**
- 无（Day 16 为调优和文档）

**Claude Code 负责生成的内容：**
- 参数调优建议
- Benchmark 对比报告

**当天验收标准（v0.3 完成）：**
- [x] RAG 回答质量达到可用水平
- [x] Benchmark 指标可量化
- [x] problem.md 有相关记录

**当天产出文件或模块：**
- `docs/rag_pipeline.md`
- `docs/benchmark_report.md`
- `benchmark/reports/`

---

### Day 17（第 17 天）— Agent Workflow 手敲（意图分类 + 路由）

**当天目标：**
手敲完成 Agent Workflow 的意图分类和路由部分。

**当天任务：**
1. 手敲 `classify_intent`
2. 手敲 `INTENT_CLASSIFICATION_PROMPT`
3. 手敲 `route_by_intent`
4. 验证意图分类准确率

**你需要手敲的核心代码：**
- `classify_intent` — 识别用户意图（knowledge_qa / order_lookup / ticket_create / ticket_lookup / fallback）
- `route_by_intent` — 根据意图路由到不同处理分支
- `INTENT_CLASSIFICATION_PROMPT` — 意图分类提示词

**Claude Code 负责生成的内容：**
- 意图分类测试用例
- 状态机骨架

**当天验收标准：**
- [x] 意图分类可以正确识别 5 种意图
- [x] 路由可以正确分发

**当天产出文件或模块：**
- 手敲完成 `backend/app/ai/agents/workflow.py` 部分方法
- 手敲完成 `backend/app/ai/agents/prompts.py`

---

### Day 18（第 18 天）— Tool Calling 手敲

**当天目标：**
手敲完成 5 个业务工具。

**当天任务：**
1. 手敲 `search_knowledge_base`
2. 手敲 `get_order_status`
3. 手敲 `create_support_ticket`
4. 手敲 `get_ticket_status`
5. 手敲 `transfer_to_human`

**你需要手敲的核心代码：**
- `search_knowledge_base` — 知识库搜索工具
- `get_order_status` — 订单状态查询工具
- `create_support_ticket` — 工单创建工具
- `get_ticket_status` — 工单状态查询工具
- `transfer_to_human` — 转人工工具

**Claude Code 负责生成的内容：**
- 工具注册器
- 工具测试用例

**当天验收标准：**
- [x] 每个工具可以独立调用
- [x] 工具返回格式符合预期
- [x] 工具异常处理正确

**当天产出文件或模块：**
- 手敲完成 `backend/app/ai/tools/customer_tools.py`

---

### Day 19（第 19 天）— Agent Workflow 手敲（工具执行 + 编排）

**当天目标：**
手敲完成 Agent Workflow 的工具执行和完整编排。

**当天任务：**
1. 手敲 `execute_tool`
2. 手敲 `run`（完整 Agent 流程）
3. 模拟各种对话场景验证 Agent

**你需要手敲的核心代码：**
- `execute_tool` — 根据 LLM 输出执行对应工具
- `run` — 完整 Agent 编排（输入校验 → 意图分类 → 路由 → 工具执行 → 回复格式化 → Trace 记录）

**Claude Code 负责生成的内容：**
- Agent Trace 记录
- Agent 集成测试

**当天验收标准：**
- [x] Agent 可以处理知识问答、订单查询、工单创建等多种场景
- [x] Agent Trace 记录完整

**当天产出文件或模块：**
- 手敲完成 `backend/app/ai/agents/workflow.py`

---

### Day 20（第 20 天）— Agent 稳定性增强

**当天目标：**
Agent 稳定性优化，JSON 输出修复，fallback 处理。

**当天任务：**
1. LLM JSON 输出解析容错
2. Fallback 流程完善
3. 工具调用超时处理
4. 意图分类边界情况处理

**你需要手敲的核心代码：**
- 无（Day 20 为稳定性优化，可以在已有代码上改进）

**Claude Code 负责生成的内容：**
- JSON 解析容错工具函数
- 超时处理装饰器

**当天验收标准（v0.4 完成）：**
- [x] Agent 可以稳定处理 20+ 轮对话不出错
- [x] JSON 解析异常有 fallback
- [x] 所有工具有超时保护

**当天产出文件或模块：**
- `backend/app/ai/agents/fallback.py`
- `backend/app/core/json_parser.py`

---

### Day 21（第 21 天）— 客服工作台前端

**当天目标：**
完善客服工作台页面。

**当天任务：**
1. 工单列表（支持筛选、分页）
2. 工单详情（对话历史 + 处理）
3. 工单状态流转（open → in_progress → resolved → closed）
4. 知识库管理页面完善

**你需要手敲的核心代码：**
- 无（Day 21 为前端开发）

**Claude Code 负责生成的内容：**
- TicketPage 完善
- TicketDetailPage
- DocumentPage 完善

**当天验收标准：**
- [x] 工单可以流转状态
- [x] 知识库管理页面可用

**当天产出文件或模块：**
- `frontend/src/pages/TicketDetailPage.tsx`
- 更新 `frontend/src/pages/TicketPage.tsx`

---

### Day 22（第 22 天）— 运营看板 + ECharts

**当天目标：**
完成运营数据看板。

**当天任务：**
1. 后端数据统计 API
2. 前端 ECharts 图表
3. 对话量统计
4. 工单处理效率统计
5. 知识库覆盖率统计

**你需要手敲的核心代码：**
- 无（Day 22 为前端图表）

**Claude Code 负责生成的内容：**
- DashboardPage ECharts 实现
- 后端统计 API

**当天验收标准：**
- [x] 看板显示对话量趋势
- [x] 看板显示工单统计数据

**当天产出文件或模块：**
- `frontend/src/pages/DashboardPage.tsx`（完善）
- `backend/app/api/v1/admin.py`

---

### Day 23（第 23 天）— 后端完善 + 测试补充

**当天目标：**
补充缺失的后端功能和测试。

**当天任务：**
1. 补充 Service 层测试
2. 补充 API 层集成测试
3. 补充 Benchmark 端到端测试
4. 后端代码 review 和重构

**你需要手敲的核心代码：**
- 无（Day 23 为测试和完善）

**Claude Code 负责生成的内容：**
- pytest 测试用例
- 代码 review 建议

**当天验收标准：**
- [x] 后端测试覆盖率 > 60%
- [x] 所有 API 有集成测试

**当天产出文件或模块：**
- `backend/tests/`（完善）

---

### Day 24（第 24 天）— 前端测试 + 体验优化

**当天目标：**
前端体验优化和错误处理。

**当天任务：**
1. 前端加载状态
2. 前端错误提示
3. 空状态处理
4. 响应式布局

**你需要手敲的核心代码：**
- 无（Day 24 为前端优化）

**Claude Code 负责生成的内容：**
- Loading/Error/Empty 组件
- 响应式样式

**当天验收标准（v0.5 完成）：**
- [x] 前端无明显体验问题
- [x] 所有 API 调用有 loading 和 error 处理

**当天产出文件或模块：**
- `frontend/src/components/`

---

### Day 25（第 25 天）— Docker 部署配置

**当天目标：**
完成 Docker 化部署。

**当天任务：**
1. 编写后端 Dockerfile
2. 编写前端 Dockerfile（Nginx 静态服务）
3. 完善 `docker-compose.yml`（PostgreSQL + Chroma + 前后端）
4. 编写 `.env.example`
5. 本地 Docker Compose 启动验证

**你需要手敲的核心代码：**
- 无（Day 25 为 DevOps）

**Claude Code 负责生成的内容：**
- Dockerfile × 2
- docker-compose.yml 完善
- `.env.example`
- Nginx 配置

**当天验收标准：**
- [x] `docker-compose up` 可以启动全部服务
- [x] 前端可以通过浏览器访问
- [x] 后端 API 可以访问
- [x] PostgreSQL 和 Chroma 正常运行

**当天产出文件或模块：**
- `backend/Dockerfile`
- `frontend/Dockerfile`
- `frontend/nginx.conf`
- `docker-compose.yml`
- `.env.example`

---

### Day 26（第 26 天）— 文档完善

**当天目标：**
完成全部项目文档。

**当天任务：**
1. 完善 `README.md`
2. 编写 `docs/architecture.md`
3. 编写 `docs/rag_pipeline.md`
4. 编写 `docs/agent_workflow.md`
5. 编写 `docs/database_design.md`
6. 编写 `docs/benchmark_report.md`
7. 编写 `docs/deployment.md`
8. 更新 `problem.md`

**你需要手敲的核心代码：**
- 无（Day 26 为文档）

**Claude Code 负责生成的内容：**
- 全部 docs 文档

**当天验收标准：**
- [x] 6 个 docs 文档完整
- [x] README 包含完整信息

**当天产出文件或模块：**
- `docs/` 全部文档

---

### Day 27（第 27 天）— 整体测试 + 修复 + 代码清理

**当天目标：**
端到端测试、Bug 修复、代码清理。

**当天任务：**
1. 端到端流程测试（上传 PDF → 问答 → 工单创建）
2. Benchmark 完整运行
3. Bug 修复
4. 代码 lint 和格式化
5. 性能检查

**你需要手敲的核心代码：**
- 无（Day 27 为测试和修复）

**Claude Code 负责生成的内容：**
- 端到端测试脚本
- Bug 修复

**当天验收标准：**
- [x] 端到端流程无阻断
- [x] Benchmark 全部通过
- [x] 无严重 Bug

**当天产出文件或模块：**
- Bug 修复 commits

---

### Day 28（第 28 天）— 最终验收 + 展示准备

**当天目标：**
最终验收和展示准备。

**当天任务：**
1. 最终验收清单逐项检查
2. 演示流程文档
3. 项目总结
4. GitHub README 最终版
5. 简历描述

**你需要手敲的核心代码：**
- 无（Day 28 为收尾）

**Claude Code 负责生成的内容：**
- 验收清单
- 演示流程

**当天验收标准（v1.0 完成）：**
- [x] 所有 v1.0 验收标准通过
- [x] 演示流程顺畅
- [x] 项目可以对外展示

**当天产出文件或模块：**
- 最终版 README.md
- 演示流程文档

---

## 三、阶段验收标准

### v0.1 MVP 验收标准（Day 7）

- [x] FastAPI 后端可以启动
- [x] React 前端可以启动
- [x] 可以上传 PDF
- [x] 可以完成基础 RAG 问答
- [x] 可以返回引用来源
- [x] 可以通过 Tool Calling 创建工单
- [x] 可以运行基础 benchmark
- [x] README 有初版说明
- [x] 数据库表全部创建
- [x] Alembic 迁移可用

### v0.2 工程化增强验收标准（Day 11）

- [x] 全局异常处理统一
- [x] 结构化日志输出
- [x] pytest 基础测试通过
- [x] 前后端 CORS 正常
- [x] 数据库迁移脚本可用
- [x] 所有 API 有参数校验

### v0.3 RAG 效果优化验收标准（Day 16）

- [x] Reranker 集成可用
- [x] 引用来源可溯源
- [x] 混合检索可用
- [x] Benchmark 数据集 > 30 条
- [x] Recall@K > 0.7
- [x] MRR > 0.6
- [x] RAG 回答质量主观评估良好

### v0.4 Agent 稳定性增强验收标准（Day 20）

- [x] 5 个 Tool Calling 工具可用
- [x] Agent Workflow 状态机运行正常
- [x] 意图分类准确率 > 85%
- [x] Tool Selection Accuracy > 80%
- [x] Agent Trace 完整记录
- [x] Fallback 流程可用
- [x] 连续 20 轮对话不出错

### v0.5 客服工作台与运营分析验收标准（Day 24）

- [x] 工单 CRUD 完整
- [x] 工单状态可流转
- [x] 客服工作台页面可用
- [x] ECharts 运营看板可用
- [x] 前端体验良好（loading / error / empty）

### v1.0 最终验收标准（Day 28）

- [x] docker-compose up 一键启动
- [x] 完整文档 6 篇
- [x] Benchmark 报告完整
- [x] 端到端流程无阻断
- [x] 代码规范统一
- [x] 项目可以对外展示

---

## 四、风险控制

| 风险 | 影响 | 概率 | 解决策略 |
|---|---|---|---|
| LangChain 版本兼容问题 | 后端无法启动 | 中 | 锁定 LangChain 版本，使用 `>=0.3,<0.4` |
| Rerank 模型加载慢 | 性能差 | 高 | MVP 使用 API 模式（Jina Reranker API），本地模型延后 |
| LLM 输出 JSON 不稳定 | Agent 失败 | 高 | 添加 JSON 解析容错 + retry 机制 + fallback |
| 向量库元数据过滤失败 | 检索不准确 | 中 | 在存入时显式设置 metadata schema，检索时验证 |
| 前后端联调 CORS 问题 | 前端无法调用 API | 中 | 后端显式配置 CORS origins，前端 dev proxy |
| Docker 环境变量问题 | 部署失败 | 中 | 提供 `.env.example`，在 docker-compose 中明确声明变量 |
| DeepSeek API 限流 | 开发中断 | 低 | 实现简单的 API 调用重试 + 本地 mock 模式 |
| Chroma 持久化路径问题 | 数据丢失 | 中 | 使用绝对路径，Docker 挂载 volume |
| PDF 解析编码问题 | 文档无法解析 | 中 | PyMuPDF 处理编码 + 异常 fallback 到纯文本 |
| 前后端类型不一致 | 联调失败 | 低 | 后端 Pydantic schema 导出 OpenAPI，前端据此定义类型 |

---

## 五、你每天需要手敲的核心代码速查表

| Day | 需要手敲的内容 | 文件 |
|---|---|---|
| Day 4 | PDF 解析 + 文本切片 | `document_service.py` |
| Day 5 | Embedding + Vector Store | `embeddings/`, `rag/vector_store.py` |
| Day 6 | RAG Pipeline + Reranker + Prompts | `rag/pipeline.py`, `rerankers/`, `rag/prompts.py` |
| Day 12 | RAG 检索 + 上下文构建 + Prompts | `rag/pipeline.py`, `rag/prompts.py` |
| Day 13 | RAG 生成 + 完整流程 | `rag/pipeline.py` |
| Day 14 | Reranker | `rerankers/bge_reranker.py` |
| Day 15 | Benchmark Runner | `benchmark/run_benchmark.py` |
| Day 17 | Agent 意图分类 + 路由 + Prompts | `agents/workflow.py`, `agents/prompts.py` |
| Day 18 | 5 个 Tool Calling 工具 | `tools/customer_tools.py` |
| Day 19 | Agent 工具执行 + 编排 | `agents/workflow.py` |

---

## 六、技术决策记录

| 决策 | 选择 | 原因 |
|---|---|---|
| 前端框架 | React + Vite | 生态丰富、Ant Design 支持好 |
| 后端框架 | FastAPI | 异步支持、自动 OpenAPI、类型安全 |
| 向量数据库 | Chroma（MVP）→ Qdrant（可选） | Chroma 零配置本地部署，适合 MVP |
| Agent 框架 | 先状态机，后 LangGraph | 初学者友好，逐步升级 |
| LLM Provider | DeepSeek API 优先 | 性价比高，适合学习 |
| Embedding | BGE API | 中文效果好 |
| Reranker | BGE Reranker / Jina Reranker | 按 API 可用性选择 |
| 数据库 | PostgreSQL | 企业级、支持 JSON 字段 |
| 部署 | Docker Compose | 一键启动，适合本地开发和演示 |

---

> **下一步：** 从 Day 1 开始执行，首先完成 `plan.md` 和 `结构.md` 的创建。
