"""
ServicePilot — FastAPI 应用入口。

企业智能客服与工单 Agent 系统后端 API。
"""
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings, check_required_settings
from app.core.exceptions import register_exception_handlers
from app.core.logging_config import setup_logging
from app.api.v1.router import api_v1_router

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理。"""
    # 启动时
    setup_logging(settings.log_level, use_json=not settings.debug)
    logger.info(f"启动 {settings.app_name} v{settings.app_version}")

    # 检查必要配置
    missing = check_required_settings()
    if missing:
        logger.warning(f"以下配置项未设置，AI 功能可能不可用: {', '.join(missing)}")
        logger.warning("请检查 .env 文件并填入正确的值")

    # 确保上传目录存在
    from pathlib import Path
    upload_dir = Path(settings.upload_dir)
    upload_dir.mkdir(parents=True, exist_ok=True)

    yield

    # 关闭时
    logger.info(f"关闭 {settings.app_name}")


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="企业智能客服与工单 Agent 系统",
    lifespan=lifespan,
)

# CORS 配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip() for o in settings.cors_origins.split(",")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册全局异常处理器
register_exception_handlers(app)

# 注册路由
app.include_router(api_v1_router)


@app.get("/health", tags=["Health"])
async def health_check():
    """健康检查端点。"""
    return {
        "status": "healthy",
        "app": settings.app_name,
        "version": settings.app_version,
    }
