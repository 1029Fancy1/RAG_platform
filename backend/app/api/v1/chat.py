"""
聊天 API 路由 — 对话创建、消息收发和对话管理。
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.database import get_db
from app.models.conversation import Conversation
from app.repositories.conversation import ConversationRepository
from app.schemas.chat import ChatRequest, ChatResponse, ConversationResponse, MessageResponse
from app.services.chat_service import ChatService

router = APIRouter(prefix="/chat")


@router.post("/", response_model=ChatResponse)
async def send_message(
    request: ChatRequest,
    db: AsyncSession = Depends(get_db),
):
    """发送聊天消息。

    若未提供 conversation_id 则自动创建新对话。
    返回助手回复及关联的对话 ID。
    """
    chat_service = ChatService(db)
    result = await chat_service.process_message(
        conversation_id=request.conversation_id,
        message=request.message,
    )
    return ChatResponse(
        conversation_id=result["conversation_id"],
        message_id=result["message_id"],
        reply=result["reply"],
        sources=result.get("sources"),
    )


@router.get("/conversations", response_model=list[ConversationResponse])
async def list_conversations(
    page: int = 1,
    page_size: int = 20,
    db: AsyncSession = Depends(get_db),
):
    """获取对话列表（分页）。"""
    repo = ConversationRepository(db)
    skip = (page - 1) * page_size
    conversations = await repo.get_all(Conversation, skip=skip, limit=page_size)
    return [
        ConversationResponse(
            id=c.id,
            title=c.title,
            status=c.status,
            created_at=c.created_at,
            updated_at=c.updated_at,
        )
        for c in conversations
    ]


@router.get("/conversations/{conversation_id}", response_model=ConversationResponse)
async def get_conversation(
    conversation_id: str,
    db: AsyncSession = Depends(get_db),
):
    """获取单个对话详情。"""
    chat_service = ChatService(db)
    conversation = await chat_service.get_conversation(conversation_id)
    if conversation is None:
        raise HTTPException(status_code=404, detail="对话不存在")
    return ConversationResponse(
        id=conversation.id,
        title=conversation.title,
        status=conversation.status,
        created_at=conversation.created_at,
        updated_at=conversation.updated_at,
    )


@router.get(
    "/conversations/{conversation_id}/messages",
    response_model=list[MessageResponse],
)
async def get_conversation_messages(
    conversation_id: str,
    db: AsyncSession = Depends(get_db),
):
    """获取指定对话的所有消息。"""
    chat_service = ChatService(db)

    # 先确认对话存在
    conversation = await chat_service.get_conversation(conversation_id)
    if conversation is None:
        raise HTTPException(status_code=404, detail="对话不存在")

    messages = await chat_service.get_conversation_messages(conversation_id)
    return [
        MessageResponse(
            id=m.id,
            role=m.role,
            content=m.content,
            sources=m.sources,
            metadata=m.extra_metadata,
            created_at=m.created_at,
        )
        for m in messages
    ]
