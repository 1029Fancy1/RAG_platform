"""
Benchmark Repository。
"""
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.benchmark import BenchmarkRun, BenchmarkResult
from app.repositories.base import BaseRepository


class BenchmarkRepository(BaseRepository[BenchmarkRun]):
    """Benchmark 评测数据访问层。"""

    def __init__(self, db: AsyncSession):
        super().__init__(db)

    # ── Run 相关 ──

    async def get_all_runs(self, skip: int = 0, limit: int = 100) -> list[BenchmarkRun]:
        """获取评测运行列表，按启动时间倒序。"""
        result = await self.db.execute(
            select(BenchmarkRun).order_by(BenchmarkRun.started_at.desc()).offset(skip).limit(limit)
        )
        return list(result.scalars().all())

    async def get_run_by_id(self, run_id: str) -> BenchmarkRun | None:
        """根据 ID 获取评测运行。"""
        result = await self.db.execute(
            select(BenchmarkRun).where(BenchmarkRun.id == run_id)
        )
        return result.scalar_one_or_none()

    # ── Result 相关 ──

    async def get_results_by_run_id(self, run_id: str, skip: int = 0, limit: int = 10000) -> list[BenchmarkResult]:
        """根据运行 ID 查询评测结果列表。"""
        result = await self.db.execute(
            select(BenchmarkResult)
            .where(BenchmarkResult.run_id == run_id)
            .offset(skip)
            .limit(limit)
        )
        return list(result.scalars().all())

    async def create_result(self, result: BenchmarkResult) -> BenchmarkResult:
        """创建单条评测结果。"""
        self.db.add(result)
        await self.db.flush()
        await self.db.refresh(result)
        return result

    async def create_results_bulk(self, results: list[BenchmarkResult]) -> list[BenchmarkResult]:
        """批量创建评测结果。"""
        self.db.add_all(results)
        await self.db.flush()
        return results
