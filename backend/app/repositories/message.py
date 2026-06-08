"""
消息 Repository。
"""
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.message import Message
from app.repositories.base import BaseRepository


class MessageRepository(BaseRepository[Message]):
    """消息数据访问层。"""

    def __init__(self, db: AsyncSession):
        super().__init__(db)

    async def get_by_conversation_id(self, conversation_id: str, skip: int = 0, limit: int = 100) -> list[Message]:
        """根据对话 ID 查询消息列表，按创建时间升序。"""
        result = await self.db.execute(
            select(Message)
            .where(Message.conversation_id == conversation_id)
            .order_by(Message.created_at.asc())
            .offset(skip)
            .limit(limit)
        )
        return list(result.scalars().all())
