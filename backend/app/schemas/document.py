"""
文档相关 Pydantic 模型。
"""
from datetime import datetime

from pydantic import BaseModel, Field


class DocumentUploadResponse(BaseModel):
    """文档上传响应。"""
    id: str
    filename: str
    file_type: str
    file_size: int
    status: str
    created_at: datetime


class DocumentResponse(BaseModel):
    """文档信息响应。"""
    id: str
    filename: str
    file_type: str
    file_size: int
    chunk_count: int
    status: str
    created_at: datetime


class DocumentListResponse(BaseModel):
    """文档列表响应。"""
    documents: list[DocumentResponse] = Field(default_factory=list, description="文档列表")
