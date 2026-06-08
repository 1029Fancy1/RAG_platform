"""
订单相关 Pydantic 模型。
"""
from datetime import datetime

from pydantic import BaseModel, Field


class OrderItemSchema(BaseModel):
    """订单商品项。"""
    name: str = Field(..., description="商品名称")
    quantity: int = Field(..., ge=1, description="数量")
    price: float = Field(..., ge=0, description="单价")


class OrderResponse(BaseModel):
    """订单响应。"""
    order_id: str
    order_number: str
    customer_name: str
    status: str
    total_amount: float
    items: list[OrderItemSchema] = Field(default_factory=list, description="商品明细")
    created_at: datetime
    updated_at: datetime
