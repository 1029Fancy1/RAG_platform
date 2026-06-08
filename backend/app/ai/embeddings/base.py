"""Abstract Embedding Provider base class."""

from abc import ABC, abstractmethod


class BaseEmbeddingProvider(ABC):
    @abstractmethod
    async def embed_texts(self, texts: list[str]) -> list[list[float]]:
        """将文本列表转换为向量列表。"""
        ...

    @abstractmethod
    async def embed_query(self, query: str) -> list[float]:
        """将单条查询转换为向量。"""
        ...
