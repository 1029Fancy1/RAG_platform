"""
工单 Repository。
"""
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.ticket import Ticket
from app.repositories.base import BaseRepository


class TicketRepository(BaseRepository[Ticket]):
    """工单数据访问层。"""

    def __init__(self, db: AsyncSession):
        super().__init__(db)

    async def list_with_filter(
        self,
        status: str | None = None,
        priority: str | None = None,
        skip: int = 0,
        limit: int = 100,
    ) -> list[Ticket]:
        """根据状态和优先级筛选工单列表，按更新时间倒序。"""
        stmt = select(Ticket).order_by(Ticket.updated_at.desc())
        if status:
            stmt = stmt.where(Ticket.status == status)
        if priority:
            stmt = stmt.where(Ticket.priority == priority)
        stmt = stmt.offset(skip).limit(limit)
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def count_with_filter(self, status: str | None = None, priority: str | None = None) -> int:
        """统计满足筛选条件的工单总数。"""
        stmt = select(func.count()).select_from(Ticket)
        if status:
            stmt = stmt.where(Ticket.status == status)
        if priority:
            stmt = stmt.where(Ticket.priority == priority)
        result = await self.db.execute(stmt)
        return result.scalar_one()
