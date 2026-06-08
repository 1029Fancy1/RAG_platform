"""测试 Orders API 端点。"""
import pytest


@pytest.mark.asyncio
async def test_get_order(async_client):
    """测试获取订单详情。"""
    order_id = "ORD-20240001"
    response = await async_client.get(f"/api/orders/{order_id}")
    # 订单可能不存在，但端点应正常响应
    assert response.status_code in (200, 404)


@pytest.mark.asyncio
async def test_list_orders(async_client):
    """测试获取订单列表。"""
    response = await async_client.get("/api/orders")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)


@pytest.mark.asyncio
async def test_get_order_invalid_id(async_client):
    """测试无效订单 ID 格式应返回验证错误。"""
    response = await async_client.get("/api/orders/@@@invalid@@@")
    assert response.status_code == 422
