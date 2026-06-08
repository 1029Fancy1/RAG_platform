"""
API v1 主路由 — 聚合所有子路由，挂载在 /api/v1 前缀下。
"""
from fastapi import APIRouter

from app.api.v1.chat import router as chat_router
from app.api.v1.documents import router as documents_router
from app.api.v1.tickets import router as tickets_router
from app.api.v1.orders import router as orders_router
from app.api.v1.benchmark import router as benchmark_router
from app.api.v1.admin import router as admin_router

api_v1_router = APIRouter(prefix="/api/v1")

api_v1_router.include_router(chat_router, tags=["Chat"])
api_v1_router.include_router(documents_router, tags=["Documents"])
api_v1_router.include_router(tickets_router, tags=["Tickets"])
api_v1_router.include_router(orders_router, tags=["Orders"])
api_v1_router.include_router(benchmark_router, tags=["Benchmark"])
api_v1_router.include_router(admin_router, tags=["Admin"])
