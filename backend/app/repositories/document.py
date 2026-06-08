"""
文档 Repository。
"""
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.document import Document
from app.repositories.base import BaseRepository


class DocumentRepository(BaseRepository[Document]):
    """文档数据访问层。"""

    def __init__(self, db: AsyncSession):
        super().__init__(db)

    async def list_with_filter(
        self,
        status: str | None = None,
        skip: int = 0,
        limit: int = 100,
    ) -> list[Document]:
        """根据状态筛选文档列表，按创建时间倒序。"""
        stmt = select(Document).order_by(Document.created_at.desc())
        if status:
            stmt = stmt.where(Document.status == status)
        stmt = stmt.offset(skip).limit(limit)
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def count_with_filter(self, status: str | None = None) -> int:
        """统计满足状态条件的文档总数。"""
        stmt = select(func.count()).select_from(Document)
        if status:
            stmt = stmt.where(Document.status == status)
        result = await self.db.execute(stmt)
        return result.scalar_one()
