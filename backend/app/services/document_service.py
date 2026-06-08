"""
文档服务 — 处理文档上传、解析、切片和状态管理。
"""
import logging
import os
import shutil
from pathlib import Path

from fastapi import UploadFile
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.models.document import Document
from app.models.document_chunk import DocumentChunk
from app.repositories.document import DocumentRepository

logger = logging.getLogger(__name__)


class DocumentService:
    """文档业务逻辑层。"""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.document_repo = DocumentRepository(db)

    async def upload_document(self, file: UploadFile) -> Document:
        """上传文档并创建数据库记录。

        Args:
            file: FastAPI UploadFile 对象。

        Returns:
            新创建的 Document 实例，状态为 "uploading"。

        Raises:
            ValueError: 文件类型不支持时抛出。
        """
        # 确保上传目录存在
        upload_dir = Path(settings.upload_dir)
        upload_dir.mkdir(parents=True, exist_ok=True)

        # 保存文件到磁盘
        file_path = upload_dir / file.filename
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        file_size = os.path.getsize(file_path)

        # 推断文件类型
        suffix = Path(file.filename).suffix.lower()
        file_type_map = {".pdf": "pdf", ".txt": "txt", ".md": "md"}
        file_type = file_type_map.get(suffix, "unknown")

        # 创建文档记录
        document = Document(
            filename=file.filename,
            file_path=str(file_path),
            file_size=file_size,
            file_type=file_type,
            status="uploading",
        )
        return await self.document_repo.create(document)

    async def get_documents(
        self, page: int, page_size: int
    ) -> tuple[list[Document], int]:
        """分页获取文档列表。

        Args:
            page: 页码。
            page_size: 每页条数。

        Returns:
            (文档列表, 总数) 元组。
        """
        skip = (page - 1) * page_size
        documents = await self.document_repo.list_with_filter(
            skip=skip, limit=page_size
        )
        total = await self.document_repo.count_with_filter()
        return documents, total

    async def get_document(self, document_id: str) -> Document:
        """根据 ID 获取文档。

        Args:
            document_id: 文档 ID。

        Returns:
            Document 实例。

        Raises:
            NotFoundException: 文档不存在时抛出。
        """
        document = await self.document_repo.get_by_id(Document, document_id)
        if document is None:
            from app.core.exceptions import NotFoundException
            raise NotFoundException(resource="文档", identifier=document_id)
        return document

    async def delete_document(self, document_id: str) -> None:
        """删除文档及其文件。

        Args:
            document_id: 文档 ID。

        Raises:
            NotFoundException: 文档不存在时抛出。
        """
        document = await self.get_document(document_id)

        # 删除磁盘上的文件
        file_path = Path(document.file_path)
        if file_path.exists():
            file_path.unlink()

        await self.document_repo.delete(document)

    def parse_pdf(self, file_path: str) -> str:
        """
        TODO: 请你手敲实现 PDF 解析逻辑。

        实现目标：
        1. 使用 PyMuPDF (fitz) 打开 PDF 文件
        2. 遍历每一页提取文本
        3. 将所有页面的文本合并返回
        4. 处理编码异常

        参考实现如下，请对照手敲，不要直接取消注释：

        # import fitz  # PyMuPDF
        # doc = fitz.open(file_path)
        # full_text = []
        # for page_num in range(len(doc)):
        #     page = doc.load_page(page_num)
        #     text = page.get_text()
        #     if text.strip():
        #         full_text.append(text)
        # doc.close()
        # return "\n\n".join(full_text)
        """
        raise NotImplementedError("请根据 TODO 手敲 parse_pdf 方法")

    def chunk_document(
        self,
        text: str,
        chunk_size: int = 500,
        chunk_overlap: int = 50,
    ) -> list[dict]:
        """
        TODO: 请你手敲实现文档切片逻辑。

        实现目标：
        1. 使用 LangChain 的 RecursiveCharacterTextSplitter 或手动实现
        2. 如果手动实现，需要处理中英文混合文本的智能切片
        3. 每个切片返回一个字典，包含 content 和 metadata（chunk_index 等）
        4. chunk_size 和 chunk_overlap 可配置

        参考实现如下，请对照手敲，不要直接取消注释：

        # from langchain_text_splitters import RecursiveCharacterTextSplitter
        # splitter = RecursiveCharacterTextSplitter(
        #     chunk_size=chunk_size,
        #     chunk_overlap=chunk_overlap,
        #     separators=["\n\n", "\n", "。", "！", "？", "；", "，", " ", ""],
        # )
        # chunk_texts = splitter.split_text(text)
        # chunks = []
        # for i, chunk_text in enumerate(chunk_texts):
        #     chunks.append({
        #         "content": chunk_text,
        #         "metadata": {"chunk_index": i},
        #     })
        # return chunks
        """
        raise NotImplementedError("请根据 TODO 手敲 chunk_document 方法")

    async def process_document(self, document_id: str) -> Document:
        """处理文档：解析 + 切片，更新状态为 ready。

        Args:
            document_id: 文档 ID。

        Returns:
            处理完成后的 Document 实例。
        """
        document = await self.get_document(document_id)

        try:
            # 更新状态为 processing
            document.status = "processing"
            await self.document_repo.update(document, {})

            # 解析 PDF
            text = self.parse_pdf(document.file_path)

            # 切片
            chunks = self.chunk_document(
                text,
                chunk_size=settings.chunk_size,
                chunk_overlap=settings.chunk_overlap,
            )

            # 保存切片到数据库
            await self._save_chunks(document_id, chunks)

            # 更新文档状态
            document.status = "ready"
            document.chunk_count = len(chunks)
            await self.document_repo.update(document, {})

            logger.info(f"文档处理完成: {document.filename}, 切片数: {len(chunks)}")

        except Exception as e:
            document.status = "error"
            await self.document_repo.update(document, {})
            logger.error(f"文档处理失败: {document.filename}, 错误: {e}")
            raise

        return document

    async def _save_chunks(
        self, document_id: str, chunks: list[dict]
    ) -> None:
        """将切片保存到 document_chunks 表。

        Args:
            document_id: 文档 ID。
            chunks: 切片字典列表，每个字典包含 content 和 metadata。
        """
        for chunk_data in chunks:
            chunk = DocumentChunk(
                document_id=document_id,
                chunk_index=chunk_data.get("metadata", {}).get("chunk_index", 0),
                content=chunk_data.get("content", ""),
                metadata=chunk_data.get("metadata"),
            )
            self.db.add(chunk)
        await self.db.flush()
