"""
对话 / 聊天相关 Pydantic 模型。
"""
from datetime import datetime

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    """单轮对话请求。"""
    conversation_id: str | None = Field(default=None, description="对话 ID，为空则新建对话")
    message: str = Field(..., min_length=1, description="用户消息内容")


class ChatResponse(BaseModel):
    """单轮对话响应。"""
    conversation_id: str = Field(..., description="对话 ID")
    message_id: str = Field(..., description="助手消息 ID")
    reply: str = Field(..., description="助手回复内容")
    sources: list[dict] | None = Field(default=None, description="引用的知识来源")


class ConversationResponse(BaseModel):
    """对话概要。"""
    id: str
    title: str | None
    status: str
    created_at: datetime
    updated_at: datetime


class MessageResponse(BaseModel):
    """对话消息。"""
    id: str
    role: str
    content: str
    sources: dict | None = None
    metadata: dict | None = None
    created_at: datetime
