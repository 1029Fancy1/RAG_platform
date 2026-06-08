"""
应用配置模块。

所有配置从 .env 文件和环境变量中读取。
"""
from pathlib import Path
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """应用全局配置。"""

    # ── Application ──
    app_name: str = "ServicePilot"
    app_version: str = "0.1.0"
    debug: bool = False
    log_level: str = "INFO"

    # ── Database ──
    database_url: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/servicepilot"
    database_url_sync: str = "postgresql://postgres:postgres@localhost:5432/servicepilot"

    # ── LLM ──
    deepseek_api_key: str = ""
    deepseek_base_url: str = "https://api.deepseek.com"
    model_name: str = "deepseek-chat"

    # ── Embedding ──
    embedding_api_url: str = ""
    embedding_model: str = "BAAI/bge-large-zh-v1.5"
    embedding_dim: int = 1024

    # ── Reranker ──
    reranker_api_url: str = ""
    reranker_model: str = "BAAI/bge-reranker-v2-m3"

    # ── Vector Store ──
    chroma_persist_dir: str = "./chroma_data"
    chroma_collection_name: str = "servicepilot_knowledge"

    # ── File Storage ──
    upload_dir: str = "./uploads"
    max_upload_size_mb: int = 50

    # ── RAG ──
    chunk_size: int = 500
    chunk_overlap: int = 50
    retrieval_top_k: int = 10
    rerank_top_n: int = 5

    # ── CORS ──
    frontend_url: str = "http://localhost:5173"
    cors_origins: str = "http://localhost:5173"

    # ── Benchmark ──
    benchmark_datasets_dir: str = "../benchmark/datasets"

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "case_sensitive": False,
    }


settings = Settings()


def check_required_settings() -> list[str]:
    """检查必要配置是否已设置，返回缺失配置的列表。"""
    missing = []
    if not settings.deepseek_api_key:
        missing.append("DEEPSEEK_API_KEY")
    return missing
