"""
订单查询 API 路由 — 根据订单号查询 Mock 订单数据。
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.database import get_db
from app.schemas.order import OrderResponse, OrderItemSchema
from app.services.order_service import OrderService

router = APIRouter(prefix="/orders")


@router.get("/{order_number}", response_model=OrderResponse)
async def get_order(
    order_number: str,
    db: AsyncSession = Depends(get_db),
):
    """根据订单号查询订单详情。"""
    order_service = OrderService(db)
    try:
        order = await order_service.get_order(order_number)
    except Exception:
        raise HTTPException(status_code=404, detail="订单不存在")

    # 解析 items JSON 字段为 OrderItemSchema 列表
    items_data = order.items if order.items else []
    items = [
        OrderItemSchema(
            name=item.get("name", ""),
            quantity=item.get("quantity", 1),
            price=item.get("price", 0.0),
        )
        for item in items_data
    ]

    return OrderResponse(
        order_id=order.id,
        order_number=order.order_number,
        customer_name=order.customer_name,
        status=order.status,
        total_amount=float(order.total_amount),
        items=items,
        created_at=order.created_at,
        updated_at=order.updated_at,
    )
