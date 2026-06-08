"""
Admin 管理 API 路由 — 系统统计与运维端点。
"""
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.database import get_db

router = APIRouter(prefix="/admin")


@router.get("/stats")
async def get_stats(
    db: AsyncSession = Depends(get_db),
):
    """获取系统基本统计数据。

    返回对话数、工单数、文档数等基础统计信息。
    当前为 MVP 占位实现，返回零值。
    """
    return {
        "conversations_count": 0,
        "tickets_count": 0,
        "documents_count": 0,
    }
