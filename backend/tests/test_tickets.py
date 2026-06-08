"""测试 Tickets API 端点。"""
import pytest


@pytest.mark.asyncio
async def test_create_ticket(async_client):
    """测试创建工单。"""
    payload = {
        "title": "测试工单-打印机故障",
        "description": "办公室打印机无法正常打印，显示纸张卡住",
        "priority": "medium",
        "category": "hardware",
    }
    response = await async_client.post("/api/tickets", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == payload["title"]
    assert "id" in data
    assert data["status"] == "open"


@pytest.mark.asyncio
async def test_list_tickets(async_client):
    """测试获取工单列表。"""
    response = await async_client.get("/api/tickets")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)


@pytest.mark.asyncio
async def test_get_ticket_not_found(async_client):
    """测试获取不存在的工单应返回 404。"""
    response = await async_client.get("/api/tickets/TK-99999999")
    assert response.status_code == 404
