"""
评测服务 — Benchmark 运行与结果管理。
"""
import logging
import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.benchmark import BenchmarkRun
from app.repositories.benchmark import BenchmarkRepository

logger = logging.getLogger(__name__)


class EvaluationService:
    """评测业务逻辑层。"""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.benchmark_repo = BenchmarkRepository(db)

    async def run_benchmark(self, dataset_name: str) -> BenchmarkRun:
        """
        启动 Benchmark 评测运行。

        TODO: 实际的 Benchmark 逻辑在 benchmark/run_benchmark.py 中实现。
        当前为 MVP 阶段，仅创建 BenchmarkRun 记录并返回。

        完成后请在此处完成调用逻辑，不要手敲：

        # from benchmark.run_benchmark import run_benchmark
        # run = run_benchmark(dataset_name=dataset_name, db=self.db)
        # return run

        Args:
            dataset_name: 数据集名称。

        Returns:
            新创建的 BenchmarkRun 实例。
        """
        run = BenchmarkRun(
            dataset_name=dataset_name,
            dataset_version="v1",
            total_queries=0,
        )
        run = await self.benchmark_repo.create(run)
        logger.info(f"Benchmark 运行已创建: {run.id}, 数据集: {dataset_name}")
        return run

    async def get_benchmark_results(
        self, page: int, page_size: int
    ) -> tuple[list[BenchmarkRun], int]:
        """分页获取 Benchmark 运行记录列表。

        Args:
            page: 页码。
            page_size: 每页条数。

        Returns:
            (运行记录列表, 总数) 元组。
        """
        skip = (page - 1) * page_size
        runs = await self.benchmark_repo.get_all_runs(
            skip=skip, limit=page_size
        )
        total = await self.benchmark_repo.count(BenchmarkRun)
        return runs, total
