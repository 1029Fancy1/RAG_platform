"""
订单 Repository。
"""
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.order import OrderMock
from app.repositories.base import BaseRepository


class OrderRepository(BaseRepository[OrderMock]):
    """订单数据访问层。"""

    def __init__(self, db: AsyncSession):
        super().__init__(db)

    async def get_by_order_number(self, order_number: str) -> OrderMock | None:
        """根据订单号查询订单。"""
        result = await self.db.execute(
            select(OrderMock).where(OrderMock.order_number == order_number)
        )
        return result.scalar_one_or_none()
