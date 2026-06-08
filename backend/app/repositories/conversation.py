"""
对话 Repository。
"""
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.conversation import Conversation
from app.repositories.base import BaseRepository


class ConversationRepository(BaseRepository[Conversation]):
    """对话数据访问层。"""

    def __init__(self, db: AsyncSession):
        super().__init__(db)

    async def get_by_user_id(self, user_id: str, skip: int = 0, limit: int = 100) -> list[Conversation]:
        """根据用户 ID 查询对话列表。"""
        result = await self.db.execute(
            select(Conversation)
            .where(Conversation.user_id == user_id)
            .order_by(Conversation.updated_at.desc())
            .offset(skip)
            .limit(limit)
        )
        return list(result.scalars().all())
