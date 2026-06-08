"""测试 Documents API 端点。"""
import pytest


@pytest.mark.asyncio
async def test_list_documents(async_client):
    """测试获取文档列表。"""
    response = await async_client.get("/api/documents")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)


@pytest.mark.asyncio
async def test_get_document_not_found(async_client):
    """测试获取不存在的文档应返回 404。"""
    response = await async_client.get("/api/documents/non-existent-id")
    assert response.status_code == 404
