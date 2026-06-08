"""
Benchmark 评测相关 Pydantic 模型。
"""
from datetime import datetime

from pydantic import BaseModel, Field


class BenchmarkRunRequest(BaseModel):
    """启动评测请求。"""
    dataset_name: str = Field(..., min_length=1, description="数据集名称")


class BenchmarkRunResponse(BaseModel):
    """评测启动响应。"""
    run_id: str
    dataset_name: str
    status: str
    started_at: datetime


class BenchmarkResultResponse(BaseModel):
    """评测结果响应。"""
    run_id: str
    total_queries: int
    avg_latency_ms: float
    recall_at_5: float
    recall_at_10: float
    mrr: float
    tool_accuracy: float | None = None
    intent_accuracy: float | None = None
