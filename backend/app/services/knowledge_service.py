"""
知识库服务 — 知识检索与 RAG Pipeline 调用。
"""
import logging

from sqlalchemy.ext.asyncio import AsyncSession

# RAGPipeline 将在 AI 层创建，此处提前占位导入
from app.ai.rag import RAGPipeline

logger = logging.getLogger(__name__)


class KnowledgeService:
    """知识库业务逻辑层。"""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def search_knowledge(
        self, query: str, top_k: int = 10
    ) -> list[dict]:
        """
        TODO: 实现知识库搜索。

        该方法将在 RAG Pipeline 完成后调用完整的检索-重排序流程：
        1. 将用户 query 向量化（通过 Embedding 模型）
        2. 在 Chroma 向量数据库中检索 top_k 个最相似文档切片
        3. 可选：通过 Reranker 对结果重排序
        4. 返回格式化后的检索结果列表

        当前为 MVP 阶段占位，直接返回空列表。

        完成后请在此处完成调用逻辑，不要手敲：

        # rag = RAGPipeline()
        # results = rag.retrieve(query=query, top_k=top_k)
        # return results

        Args:
            query: 搜索查询文本。
            top_k: 返回结果数量。

        Returns:
            检索结果列表，每个元素为包含 content、score、metadata 等的字典。
        """
        return []
