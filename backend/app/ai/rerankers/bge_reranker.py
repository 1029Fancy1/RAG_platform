"""
BGE Reranker — 候选文档精排

============================================
⚠️  核心学习模块：rerank 方法需要你手敲
============================================
"""
import logging
from app.core.config import settings

logger = logging.getLogger(__name__)


class BGEReranker:
    """BGE Reranker — 对检索结果重新打分精排。"""

    def __init__(self):
        self.api_url = settings.reranker_api_url
        self.model = settings.reranker_model

    async def rerank(self, query: str, documents: list[str], top_n: int | None = None) -> list[float]:
        """
        TODO: 请你手敲实现 Rerank 精排逻辑。

        实现目标：
        1. 接收 query 和候选文档文本列表
        2. 调用 BGE Reranker API（或 Jina Reranker API）进行精排
        3. 返回每个文档的相关性分数列表
        4. 分数顺序与输入 documents 一致
        5. 考虑 top_n 截断以节省计算

        输入：
        - query: 用户查询字符串
        - documents: 候选文档文本列表
        - top_n: 返回前 N 个的最高分（如果 API 支持）

        输出：
        - list[float]: 与 documents 一一对应的相关性分数

        注意：
        - Reranker API 通常比 Embedding API 慢，注意超时设置
        - 如果 API 不可用，可以 fallback 为返回全 1.0（等于不做 Rerank）

        参考实现如下，请对照手敲，不要直接取消注释：

        # import httpx
        # headers = {
        #     "Content-Type": "application/json",
        #     "Authorization": f"Bearer {settings.deepseek_api_key}",
        # }
        # payload = {
        #     "model": self.model,
        #     "query": query,
        #     "documents": documents,
        #     "top_n": top_n or len(documents),
        # }
        # async with httpx.AsyncClient() as client:
        #     response = await client.post(
        #         f"{self.api_url}/rerank",
        #         headers=headers,
        #         json=payload,
        #         timeout=60.0,
        #     )
        #     response.raise_for_status()
        #     data = response.json()
        #     # 按 index 排序，确保返回顺序与输入一致
        #     results = sorted(data["results"], key=lambda x: x["index"])
        #     scores = [r["relevance_score"] for r in results]
        #     return scores
        """
        raise NotImplementedError("请根据 TODO 手敲 rerank 方法")
