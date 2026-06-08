"""
种子数据脚本。

用于初始化数据库中的模拟数据（Mock 订单、示例用户等）。
"""
import logging
from datetime import datetime, timezone

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

logger = logging.getLogger(__name__)


MOCK_ORDERS = [
    {
        "order_number": "ORD-20240001",
        "customer_name": "张三",
        "status": "delivered",
        "total_amount": 299.00,
        "items": [{"name": "智能音箱 Pro", "quantity": 1, "price": 299.00}],
    },
    {
        "order_number": "ORD-20240002",
        "customer_name": "李四",
        "status": "shipped",
        "total_amount": 1580.00,
        "items": [
            {"name": "机械键盘 K8", "quantity": 1, "price": 780.00},
            {"name": "鼠标垫 XXL", "quantity": 2, "price": 400.00},
        ],
    },
    {
        "order_number": "ORD-20240003",
        "customer_name": "王五",
        "status": "pending",
        "total_amount": 49.90,
        "items": [{"name": "数据线 USB-C", "quantity": 3, "price": 49.90}],
    },
    {
        "order_number": "ORD-20240004",
        "customer_name": "赵六",
        "status": "cancelled",
        "total_amount": 5999.00,
        "items": [{"name": "显示器 4K 27寸", "quantity": 1, "price": 5999.00}],
    },
    {
        "order_number": "ORD-20240005",
        "customer_name": "孙七",
        "status": "refunded",
        "total_amount": 199.00,
        "items": [{"name": "无线耳机", "quantity": 1, "price": 199.00}],
    },
]


async def seed_orders(db: AsyncSession) -> None:
    """
    初始化模拟订单数据。

    仅当 orders_mock 表为空时插入数据。
    """
    from app.models.order import OrderMock

    result = await db.execute(text("SELECT COUNT(*) FROM orders_mock"))
    count = result.scalar()
    if count > 0:
        logger.info(f"orders_mock 已有 {count} 条数据，跳过种子数据初始化")
        return

    now = datetime.now(timezone.utc)
    for order_data in MOCK_ORDERS:
        order = OrderMock(
            order_number=order_data["order_number"],
            customer_name=order_data["customer_name"],
            status=order_data["status"],
            total_amount=order_data["total_amount"],
            items=order_data["items"],
            created_at=now,
            updated_at=now,
        )
        db.add(order)

    await db.flush()
    logger.info(f"已插入 {len(MOCK_ORDERS)} 条模拟订单数据")
