"""BGE Embedding Provider

TODO: 请你手敲实现 BGE Embedding 调用逻辑。

你可以选择：
1. 调用本地 BGE 模型（通过 sentence-transformers）
2. 调用 BGE API 服务（如 SiliconFlow、ModelScope 等提供的 API）
3. 调用其他兼容 OpenAI Embedding API 的服务
"""
import logging
from app.ai.embeddings.base import BaseEmbeddingProvider
from app.core.config import settings

logger = logging.getLogger(__name__)


class BGEEmbeddingProvider(BaseEmbeddingProvider):
    """BGE Embedding Provider — 将文本转换为向量。"""

    def __init__(self):
        self.api_url = settings.embedding_api_url
        self.model = settings.embedding_model

    async def embed_texts(self, texts: list[str]) -> list[list[float]]:
        """
        TODO: 请你手敲实现批量文本向量化逻辑。

        实现目标：
        1. 接收文本列表 texts
        2. 调用 Embedding API（如 BGE、OpenAI 兼容 API）
        3. 返回对应向量列表，每个向量为 list[float]

        注意：
        - API 调用需要设置正确的 Content-Type 和 Authorization
        - 返回的向量维度应与 settings.embedding_dim 一致
        - 考虑添加重试机制处理 API 限流

        参考实现如下，请对照手敲，不要直接取消注释：

        # import httpx
        # headers = {
        #     "Content-Type": "application/json",
        #     "Authorization": f"Bearer {settings.deepseek_api_key}",
        # }
        # payload = {
        #     "model": self.model,
        #     "input": texts,
        # }
        # async with httpx.AsyncClient() as client:
        #     response = await client.post(
        #         f"{self.api_url}/embeddings",
        #         headers=headers,
        #         json=payload,
        #         timeout=30.0,
        #     )
        #     response.raise_for_status()
        #     data = response.json()
        #     embeddings = [item["embedding"] for item in data["data"]]
        #     return embeddings
        """
        raise NotImplementedError("请根据 TODO 手敲 embed_texts 方法")

    async def embed_query(self, query: str) -> list[float]:
        """
        TODO: 请你手敲实现单条查询向量化逻辑。

        实现目标：
        1. 接收单条查询字符串
        2. 调用 Embedding API 获取向量
        3. 返回向量

        提示：可以先调用 embed_texts([query])，然后取第一个结果。

        参考实现如下，请对照手敲，不要直接取消注释：

        # embeddings = await self.embed_texts([query])
        # return embeddings[0]
        """
        raise NotImplementedError("请根据 TODO 手敲 embed_query 方法")
