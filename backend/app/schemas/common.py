"""
通用 Pydantic 模型：分页、错误响应、健康检查。
"""
from typing import Generic, TypeVar

from pydantic import BaseModel, Field


T = TypeVar("T")


class PaginationParams(BaseModel):
    """分页查询参数。"""
    page: int = Field(default=1, ge=1, description="页码，从 1 开始")
    page_size: int = Field(default=20, ge=1, le=100, description="每页条数，最大 100")


class PaginatedResponse(BaseModel, Generic[T]):
    """泛型分页响应。"""
    items: list[T] = Field(default_factory=list, description="数据列表")
    total: int = Field(..., description="总记录数")
    page: int = Field(..., description="当前页码")
    page_size: int = Field(..., description="每页条数")


class ErrorResponse(BaseModel):
    """标准错误响应。"""
    error: str = Field(..., description="错误描述")
    code: int = Field(..., description="HTTP 状态码或业务错误码")
    path: str = Field(..., description="请求路径")
    detail: dict | None = Field(default=None, description="附加详情")


class HealthResponse(BaseModel):
    """健康检查响应。"""
    status: str = Field(..., description="服务状态")
    app: str = Field(..., description="应用名称")
    version: str = Field(..., description="应用版本")
