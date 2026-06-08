"""
工单服务 — 处理工单的创建、查询和更新。
"""
import logging

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.ticket import Ticket
from app.repositories.ticket import TicketRepository

logger = logging.getLogger(__name__)


class TicketService:
    """工单业务逻辑层。"""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.ticket_repo = TicketRepository(db)

    async def create_ticket(
        self,
        conversation_id: str | None = None,
        title: str = "",
        description: str = "",
        priority: str = "medium",
    ) -> Ticket:
        """创建工单。

        Args:
            conversation_id: 关联的对话 ID（可选）。
            title: 工单标题。
            description: 工单描述。
            priority: 优先级（low / medium / high / urgent）。

        Returns:
            新创建的 Ticket 实例。
        """
        ticket = Ticket(
            conversation_id=conversation_id,
            title=title,
            description=description,
            priority=priority,
            status="open",
        )
        return await self.ticket_repo.create(ticket)

    async def get_tickets(
        self,
        page: int,
        page_size: int,
        status: str | None = None,
        priority: str | None = None,
    ) -> tuple[list[Ticket], int]:
        """分页查询工单列表，支持按状态和优先级筛选。

        Args:
            page: 页码。
            page_size: 每页条数。
            status: 按状态筛选（可选）。
            priority: 按优先级筛选（可选）。

        Returns:
            (工单列表, 总数) 元组。
        """
        skip = (page - 1) * page_size
        tickets = await self.ticket_repo.list_with_filter(
            status=status,
            priority=priority,
            skip=skip,
            limit=page_size,
        )
        total = await self.ticket_repo.count_with_filter(
            status=status, priority=priority
        )
        return tickets, total

    async def get_ticket(self, ticket_id: str) -> Ticket:
        """根据 ID 获取工单。

        Args:
            ticket_id: 工单 ID。

        Returns:
            Ticket 实例。

        Raises:
            NotFoundException: 工单不存在时抛出。
        """
        ticket = await self.ticket_repo.get_by_id(Ticket, ticket_id)
        if ticket is None:
            from app.core.exceptions import NotFoundException
            raise NotFoundException(resource="工单", identifier=ticket_id)
        return ticket

    async def update_ticket(
        self, ticket_id: str, updates: dict
    ) -> Ticket:
        """更新工单信息。

        Args:
            ticket_id: 工单 ID。
            updates: 要更新的字段字典。

        Returns:
            更新后的 Ticket 实例。

        Raises:
            NotFoundException: 工单不存在时抛出。
        """
        ticket = await self.get_ticket(ticket_id)
        return await self.ticket_repo.update(ticket, updates)
