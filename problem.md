# ServicePilot 开发问题记录

本文件用于记录 ServicePilot 开发过程中遇到的 Bug、问题、排查过程、修复方案和经验总结。

---

## 问题记录模板

### 问题编号

P-YYYYMMDD-001

### 所属模块

例如：Backend / Frontend / RAG / Agent / Database / Docker / Benchmark

### 问题描述

清楚描述问题现象。

### 复现步骤

1.
2.
3.

### 报错信息

```text
在这里粘贴报错堆栈或关键日志
```

### 初步判断

说明你认为可能的原因。

### 排查过程

1. 检查了什么
2. 发现了什么
3. 排除了什么

### 根因分析

说明真正原因。

### 修复方案

说明最终如何修复。

### 修改文件

- `path/to/file.py`

### 修复后的验证

说明如何确认问题已经解决。

### 经验总结

记录这次问题带来的经验。

---

## 常见问题参考

以下是在开发此类项目时常见的问题和解决策略，提前了解可以少走弯路。

---

### 参考示例 1：FastAPI CORS 跨域问题

**问题编号：** P-REF-001

**所属模块：** Backend

**问题描述：**
前端调用后端 API 时，浏览器报错 `Access-Control-Allow-Origin` 相关错误，请求被 CORS 策略阻止。

**常见原因：**
- FastAPI 未添加 CORS 中间件
- `allow_origins` 写成了 `["*"]`（FastAPI 不允许 `*` 和 `allow_credentials=True` 同时使用）
- Docker 环境中前端访问地址与配置不一致

**标准解决：**

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Vite 默认端口
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

**经验总结：**
- 开发环境显式写前端 URL，不要用 `*`
- Docker 环境需要配置 `FRONTEND_URL` 环境变量
- 可以在 `.env` 中用逗号分隔配置多个 origins

---

### 参考示例 2：SQLAlchemy 连接 PostgreSQL 失败

**问题编号：** P-REF-002

**所属模块：** Database

**问题描述：**
启动后端时出现 `could not connect to server: Connection refused` 或 `password authentication failed`。

**常见原因：**
- PostgreSQL 未启动
- `DATABASE_URL` 环境变量格式错误
- Docker Compose 中 `depends_on` 只等待容器启动，不等待数据库就绪
- 数据库名、用户名、密码不匹配

**标准解决：**

```python
# database.py — 带重试的数据库连接
import time
from sqlalchemy import create_engine
from sqlalchemy.exc import OperationalError

def get_engine(database_url: str, max_retries: int = 5):
    for attempt in range(max_retries):
        try:
            engine = create_engine(database_url)
            with engine.connect():
                return engine
        except OperationalError:
            if attempt == max_retries - 1:
                raise
            time.sleep(2)
```

**经验总结：**
- Docker Compose 中推荐使用 `healthcheck` 确保数据库就绪
- `DATABASE_URL` 格式：`postgresql://user:password@host:port/dbname`
- 密码有特殊字符时需要 URL encode

---

### 参考示例 3：Chroma 向量库路径问题

**问题编号：** P-REF-003

**所属模块：** RAG / Vector Store

**问题描述：**
Chroma 初始化失败或数据在重启后丢失。

**常见原因：**
- 使用默认内存模式（`chromadb.Client()`），重启后数据丢失
- 持久化路径使用了相对路径，工作目录变化导致找不到数据
- Docker 中路径未挂载到宿主机

**标准解决：**

```python
import chromadb
from pathlib import Path

# 使用绝对路径
persist_dir = Path(__file__).resolve().parent.parent.parent / "chroma_data"
client = chromadb.PersistentClient(path=str(persist_dir))
```

**经验总结：**
- 开发环境用绝对路径
- Docker 中挂载 volume `./chroma_data:/app/chroma_data`
- 确认 `.gitignore` 中包含 `chroma_data/`

---

### 参考示例 4：LLM API Key 未读取

**问题编号：** P-REF-004

**所属模块：** AI / LLM

**问题描述：**
调用 LLM API 时报认证错误：`Invalid API Key` 或 `AuthenticationError`。

**常见原因：**
- 忘记创建 `.env` 文件
- 环境变量名拼写错误（如 `DEEPSEEK_API_KEY` vs `DEEPSEEK_KEY`）
- Docker 中未传递环境变量
- `.env` 文件路径不正确

**标准解决：**

```python
# config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    deepseek_api_key: str = ""
    deepseek_base_url: str = "https://api.deepseek.com"
    model_name: str = "deepseek-chat"

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}

# 启动时检查
settings = Settings()
if not settings.deepseek_api_key:
    raise ValueError("DEEPSEEK_API_KEY 未设置，请检查 .env 文件")
```

**经验总结：**
- 提供 `.env.example` 模板文件
- 启动时显式检查关键配置项
- 不要在代码中硬编码 API Key

---

### 参考示例 5：LLM JSON 输出解析失败

**问题编号：** P-REF-005

**所属模块：** AI / Agent

**问题描述：**
Agent 依赖 LLM 返回结构化 JSON，但 LLM 有时输出纯文本、Markdown 包裹的 JSON 或 JSON 格式错误。

**常见原因：**
- LLM 在 JSON 前后添加了说明文字
- JSON 中包含非法字符（如未转义的换行符）
- LLM 输出的 JSON 字段名与预期不一致
- Token 限制导致 JSON 被截断

**标准解决：**

```python
import json
import re

def safe_json_parse(text: str) -> dict:
    """容错解析 LLM 输出的 JSON。"""
    # 1. 尝试直接解析
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    # 2. 尝试从 Markdown 代码块中提取
    code_block = re.search(r"```(?:json)?\s*([\s\S]*?)\s*```", text)
    if code_block:
        try:
            return json.loads(code_block.group(1))
        except json.JSONDecodeError:
            pass

    # 3. 尝试提取第一个 { } 块
    brace_match = re.search(r"\{[\s\S]*\}", text)
    if brace_match:
        try:
            return json.loads(brace_match.group(0))
        except json.JSONDecodeError:
            pass

    # 4. 全部失败，返回错误标记
    raise ValueError(f"无法解析 LLM 输出为 JSON: {text[:200]}...")
```

**经验总结：**
- 在 Prompt 中明确要求 "只输出 JSON，不要加其他内容"
- 使用 LangChain 的 `JsonOutputParser` 或自定义容错解析
- 添加 retry 机制（解析失败时让 LLM 重新生成）
- 记录解析失败的原始输出，持续优化 Prompt

---

## 实际开发问题记录

> 以下是实际开发中遇到的问题，按时间倒序排列。

---

<!-- 问题记录在此行以下添加 -->

<!-- P-YYYYMMDD-001: 待添加 -->

---

> **使用说明：** 每次遇到 Bug 并修复后，按模板追加到"实际开发问题记录"区域。不要删除已有内容。
