"""
订单服务 — 处理订单查询。
"""
import logging

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import NotFoundException
from app.models.order import OrderMock
from app.repositories.order import OrderRepository

logger = logging.getLogger(__name__)


class OrderService:
    """订单业务逻辑层。"""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.order_repo = OrderRepository(db)

    async def get_order(self, order_number: str) -> OrderMock:
        """根据订单号查询订单。

        Args:
            order_number: 订单号。

        Returns:
            OrderMock 实例。

        Raises:
            NotFoundException: 订单不存在时抛出。
        """
        order = await self.order_repo.get_by_order_number(order_number)
        if order is None:
            raise NotFoundException(resource="订单", identifier=order_number)
        return order
