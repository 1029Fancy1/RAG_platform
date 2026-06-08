"""
Benchmark 评测 API 路由 — 启动评测运行并查看结果。
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.database import get_db
from app.schemas.benchmark import (
    BenchmarkRunRequest,
    BenchmarkRunResponse,
    BenchmarkResultResponse,
)
from app.services.evaluation_service import EvaluationService

router = APIRouter(prefix="/benchmark")


@router.post("/run", response_model=BenchmarkRunResponse)
async def trigger_benchmark(
    request: BenchmarkRunRequest,
    db: AsyncSession = Depends(get_db),
):
    """启动一次 Benchmark 评测运行。

    当前为 MVP 占位实现，仅创建运行记录。
    实际的评测逻辑位于 benchmark/run_benchmark.py（待实现）。
    """
    evaluation_service = EvaluationService(db)
    run = await evaluation_service.run_benchmark(
        dataset_name=request.dataset_name,
    )
    return BenchmarkRunResponse(
        run_id=run.id,
        dataset_name=run.dataset_name,
        status="created",
        started_at=run.started_at,
    )


@router.get("/results", response_model=list[BenchmarkResultResponse])
async def list_benchmark_results(
    page: int = 1,
    page_size: int = 20,
    db: AsyncSession = Depends(get_db),
):
    """获取 Benchmark 评测运行记录列表（分页）。"""
    evaluation_service = EvaluationService(db)
    runs, _ = await evaluation_service.get_benchmark_results(page, page_size)
    return [
        BenchmarkResultResponse(
            run_id=r.id,
            total_queries=r.total_queries,
            avg_latency_ms=r.avg_latency_ms,
            recall_at_5=r.recall_at_5,
            recall_at_10=r.recall_at_10,
            mrr=r.mrr,
            tool_accuracy=r.tool_accuracy,
            intent_accuracy=r.intent_accuracy,
        )
        for r in runs
    ]


@router.get("/results/{run_id}", response_model=BenchmarkResultResponse)
async def get_benchmark_result(
    run_id: str,
    db: AsyncSession = Depends(get_db),
):
    """获取某次 Benchmark 运行的详细结果。"""
    from app.repositories.benchmark import BenchmarkRepository
    repo = BenchmarkRepository(db)
    run = await repo.get_run_by_id(run_id)
    if run is None:
        raise HTTPException(status_code=404, detail="评测运行记录不存在")
    return BenchmarkResultResponse(
        run_id=run.id,
        total_queries=run.total_queries,
        avg_latency_ms=run.avg_latency_ms,
        recall_at_5=run.recall_at_5,
        recall_at_10=run.recall_at_10,
        mrr=run.mrr,
        tool_accuracy=run.tool_accuracy,
        intent_accuracy=run.intent_accuracy,
    )
