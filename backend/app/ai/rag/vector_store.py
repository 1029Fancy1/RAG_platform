"""
Vector Store (Chroma) 封装

============================================
⚠️  核心学习模块：add_chunks / similarity_search 需要你手敲
============================================
"""
import logging
import uuid
import chromadb
from app.core.config import settings

logger = logging.getLogger(__name__)


class VectorStore:
    """Chroma Vector Store 封装 — 负责向量存储与检索。"""

    def __init__(self):
        self.client = chromadb.PersistentClient(path=settings.chroma_persist_dir)
        self.collection_name = settings.chroma_collection_name
        self._collection = None

    def get_or_create_collection(self) -> chromadb.Collection:
        """获取或创建 Chroma 集合。

        Returns:
            chromadb.Collection: Chroma 集合实例
        """
        if self._collection is None:
            try:
                self._collection = self.client.get_collection(self.collection_name)
                logger.info(f"Loaded existing Chroma collection: {self.collection_name}")
            except Exception:
                self._collection = self.client.create_collection(
                    name=self.collection_name,
                    metadata={"hnsw:space": "cosine"},
                )
                logger.info(f"Created new Chroma collection: {self.collection_name}")
        return self._collection

    def get_collection_stats(self) -> dict:
        """获取集合统计信息。"""
        collection = self.get_or_create_collection()
        count = collection.count()
        return {"name": self.collection_name, "document_count": count}

    async def add_chunks(self, chunks: list[dict], embeddings: list[list[float]]) -> list[str]:
        """
        TODO: 请你手敲实现将文档块添加到 Chroma 集合的逻辑。

        实现目标：
        1. 确保 collection 已创建
        2. 为每个 chunk 生成唯一 ID
        3. 提取每个 chunk 的 content 作为 document
        4. 提取每个 chunk 的 metadata
        5. 调用 collection.add() 写入 Chroma
        6. 返回添加的 ID 列表

        输入：
        - chunks: [{"content": str, "metadata": dict}, ...]
        - embeddings: [[float, ...], ...] 对应的向量列表

        输出：
        - list[str]: 添加成功的 chunk ID 列表

        注意：
        - chunks 和 embeddings 数量必须一致
        - metadata 中的值需要转为基本类型（str, int, float, bool）

        参考实现如下，请对照手敲，不要直接取消注释：

        # collection = self.get_or_create_collection()
        # ids = [str(uuid.uuid4()) for _ in chunks]
        # documents = [chunk["content"] for chunk in chunks]
        #
        # # 清洗 metadata：Chroma 只接受 str, int, float, bool 类型
        # metadatas = []
        # for chunk in chunks:
        #     meta = {}
        #     for k, v in chunk.get("metadata", {}).items():
        #         if isinstance(v, (str, int, float, bool)):
        #             meta[k] = v
        #         else:
        #             meta[k] = str(v)
        #     metadatas.append(meta)
        #
        # collection.add(
        #     ids=ids,
        #     documents=documents,
        #     embeddings=embeddings,
        #     metadatas=metadatas,
        # )
        # logger.info(f"Added {len(ids)} chunks to Chroma collection '{self.collection_name}'")
        # return ids
        """
        raise NotImplementedError("请根据 TODO 手敲 add_chunks 方法")

    async def similarity_search(self, query_embedding: list[float], top_k: int = 10) -> list[dict]:
        """
        TODO: 请你手敲实现向量相似度检索逻辑。

        实现目标：
        1. 确保 collection 已创建
        2. 调用 collection.query() 执行相似度检索
        3. 解析返回结果，构建统一格式的 chunk 列表
        4. 每个结果包含 content、metadata、score

        输入：
        - query_embedding: 查询向量
        - top_k: 返回结果数量

        输出：
        - list[dict]: 每个 dict 包含:
          {
            "content": str,      # 文档内容
            "metadata": dict,    # 元数据（来源、页码等）
            "score": float,      # 相似度分数（距离转换为相似度，越相似越接近1.0）
            "id": str,           # chunk ID
          }

        注意：
        - Chroma 的 cosine 距离需要转换为相似度：相似度 = 1 - 距离
        - 按相似度降序排列

        参考实现如下，请对照手敲，不要直接取消注释：

        # collection = self.get_or_create_collection()
        # results = collection.query(
        #     query_embeddings=[query_embedding],
        #     n_results=top_k,
        #     include=["documents", "metadatas", "distances"],
        # )
        #
        # chunks = []
        # if results["ids"] and results["ids"][0]:
        #     for i, chunk_id in enumerate(results["ids"][0]):
        #         distance = results["distances"][0][i] if results.get("distances") else 1.0
        #         # 将 cosine 距离转换为相似度
        #         similarity = 1.0 - distance
        #         chunks.append({
        #             "id": chunk_id,
        #             "content": results["documents"][0][i] if results.get("documents") else "",
        #             "metadata": results["metadatas"][0][i] if results.get("metadatas") else {},
        #             "score": similarity,
        #         })
        #
        # logger.debug(f"Similarity search returned {len(chunks)} results for top_k={top_k}")
        # return chunks
        """
        raise NotImplementedError("请根据 TODO 手敲 similarity_search 方法")
