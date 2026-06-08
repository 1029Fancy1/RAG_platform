"""
工单相关 Pydantic 模型。
"""
from datetime import datetime

from pydantic import BaseModel, Field


class TicketCreateRequest(BaseModel):
    """创建工单请求。"""
    title: str = Field(..., min_length=1, description="工单标题")
    description: str = Field(..., min_length=1, description="工单描述")
    priority: str = Field(default="medium", description="优先级：low / medium / high / urgent")


class TicketUpdateRequest(BaseModel):
    """更新工单请求。"""
    status: str | None = Field(default=None, description="工单状态")
    assignee: str | None = Field(default=None, description="指派人")
    resolution: str | None = Field(default=None, description="解决说明")


class TicketResponse(BaseModel):
    """工单响应。"""
    id: str
    title: str
    description: str
    priority: str
    status: str
    assignee: str | None = None
    resolution: str | None = None
    conversation_id: str | None = None
    created_at: datetime
    updated_at: datetime


class TicketListResponse(BaseModel):
    """工单列表响应。"""
    tickets: list[TicketResponse] = Field(default_factory=list, description="工单列表")
