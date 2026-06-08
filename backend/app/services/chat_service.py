"""
聊天服务 — 处理对话创建、消息保存和对话流程。
"""
import logging

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.conversation import Conversation
from app.models.message import Message
from app.repositories.conversation import ConversationRepository
from app.repositories.message import MessageRepository

logger = logging.getLogger(__name__)


class ChatService:
    """聊天业务逻辑层。"""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.conversation_repo = ConversationRepository(db)
        self.message_repo = MessageRepository(db)

    async def create_conversation(
        self, user_id: str | None = None
    ) -> Conversation:
        """创建新对话会话。

        Args:
            user_id: 可选，关联的用户 ID。

        Returns:
            新创建的 Conversation 实例。
        """
        conversation = Conversation(user_id=user_id)
        return await self.conversation_repo.create(conversation)

    async def get_conversation(
        self, conversation_id: str
    ) -> Conversation | None:
        """根据 ID 获取对话会话。

        Args:
            conversation_id: 对话 ID。

        Returns:
            Conversation 实例，不存在则返回 None。
        """
        return await self.conversation_repo.get_by_id(
            Conversation, conversation_id
        )

    async def get_conversation_messages(
        self, conversation_id: str
    ) -> list[Message]:
        """获取指定对话的所有消息。

        Args:
            conversation_id: 对话 ID。

        Returns:
            Message 列表，按创建时间升序排列。
        """
        return await self.message_repo.get_by_conversation_id(conversation_id)

    async def save_message(
        self,
        conversation_id: str,
        role: str,
        content: str,
        sources: dict | None = None,
        metadata: dict | None = None,
    ) -> Message:
        """保存一条消息到数据库。

        Args:
            conversation_id: 所属对话 ID。
            role: 角色（user / assistant / system）。
            content: 消息正文。
            sources: 引用来源（可选）。
            metadata: 附加元数据（可选）。

        Returns:
            新创建的 Message 实例。
        """
        message = Message(
            conversation_id=conversation_id,
            role=role,
            content=content,
            sources=sources,
            metadata=metadata,
        )
        return await self.message_repo.create(message)

    async def process_message(
        self,
        conversation_id: str | None,
        message: str,
    ) -> dict:
        """处理用户消息的主流程。

        1. 若无 conversation_id 则创建新对话。
        2. 保存用户消息。
        3. 生成助手回复（当前为 MVP 占位回复）。
        4. 保存助手消息。
        5. 返回响应字典。

        Args:
            conversation_id: 对话 ID，为空则新建。
            message: 用户消息内容。

        Returns:
            包含 conversation_id, message_id, reply, sources 的字典。
        """
        # 1. 获取或创建对话
        if conversation_id is None:
            conversation = await self.create_conversation()
            conversation_id = conversation.id
        else:
            conversation = await self.get_conversation(conversation_id)
            if conversation is None:
                conversation = await self.create_conversation()
                conversation_id = conversation.id

        # 2. 保存用户消息
        await self.save_message(
            conversation_id=conversation_id,
            role="user",
            content=message,
        )

        # 3. 生成助手占位回复（RAG 和 Agent 功能正在开发中）
        reply = (
            f"您好！我是 ServicePilot 智能客服助手。"
            f"当前为 MVP 占位回复，RAG 和 Agent 功能正在开发中。"
            f"您的问题：「{message}」"
        )

        # 4. 保存助手消息
        assistant_message = await self.save_message(
            conversation_id=conversation_id,
            role="assistant",
            content=reply,
        )

        # 5. 返回响应
        return {
            "conversation_id": conversation_id,
            "message_id": assistant_message.id,
            "reply": reply,
            "sources": None,
        }
