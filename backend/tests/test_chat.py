"""测试 Chat API 端点。"""
import pytest


@pytest.mark.asyncio
async def test_chat_send_message(async_client):
    """测试发送聊天消息并获取回复。"""
    payload = {
        "message": "你好，请帮我查询订单状态",
        "session_id": "test-session-001",
    }
    response = await async_client.post("/api/chat", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "reply" in data
    assert data["session_id"] == "test-session-001"


@pytest.mark.asyncio
async def test_chat_empty_message(async_client):
    """测试发送空消息应返回错误。"""
    payload = {
        "message": "",
        "session_id": "test-session-002",
    }
    response = await async_client.post("/api/chat", json=payload)
    assert response.status_code == 422
