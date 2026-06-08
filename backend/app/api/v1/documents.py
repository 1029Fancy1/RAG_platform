"""
文档管理 API 路由 — 文档上传、查询、删除与重新处理。
"""
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.database import get_db
from app.schemas.document import DocumentUploadResponse, DocumentResponse
from app.services.document_service import DocumentService

router = APIRouter(prefix="/documents")


@router.post("/upload", response_model=DocumentUploadResponse)
async def upload_document(
    file: UploadFile = File(..., description="要上传的文档文件"),
    db: AsyncSession = Depends(get_db),
):
    """上传文档。

    支持 PDF、TXT、MD 格式文件。
    上传后文档状态为 "uploading"，需调用 reprocess 接口进行解析处理。
    """
    document_service = DocumentService(db)
    document = await document_service.upload_document(file)
    return DocumentUploadResponse(
        id=document.id,
        filename=document.filename,
        file_type=document.file_type,
        file_size=document.file_size,
        status=document.status,
        created_at=document.created_at,
    )


@router.get("/", response_model=list[DocumentResponse])
async def list_documents(
    page: int = 1,
    page_size: int = 20,
    db: AsyncSession = Depends(get_db),
):
    """获取文档列表（分页）。"""
    document_service = DocumentService(db)
    documents, _ = await document_service.get_documents(page, page_size)
    return [
        DocumentResponse(
            id=d.id,
            filename=d.filename,
            file_type=d.file_type,
            file_size=d.file_size,
            chunk_count=d.chunk_count,
            status=d.status,
            created_at=d.created_at,
        )
        for d in documents
    ]


@router.get("/{document_id}", response_model=DocumentResponse)
async def get_document(
    document_id: str,
    db: AsyncSession = Depends(get_db),
):
    """获取单个文档详情。"""
    document_service = DocumentService(db)
    try:
        document = await document_service.get_document(document_id)
    except Exception:
        raise HTTPException(status_code=404, detail="文档不存在")
    return DocumentResponse(
        id=document.id,
        filename=document.filename,
        file_type=document.file_type,
        file_size=document.file_size,
        chunk_count=document.chunk_count,
        status=document.status,
        created_at=document.created_at,
    )


@router.delete("/{document_id}")
async def delete_document(
    document_id: str,
    db: AsyncSession = Depends(get_db),
):
    """删除文档及其关联文件。"""
    document_service = DocumentService(db)
    try:
        await document_service.delete_document(document_id)
    except Exception:
        raise HTTPException(status_code=404, detail="文档不存在")
    return {"message": "文档已删除", "document_id": document_id}


@router.post("/{document_id}/reprocess", response_model=DocumentResponse)
async def reprocess_document(
    document_id: str,
    db: AsyncSession = Depends(get_db),
):
    """重新处理文档（解析 + 切片 + 更新状态）。"""
    document_service = DocumentService(db)
    try:
        document = await document_service.process_document(document_id)
    except NotImplementedError:
        raise HTTPException(
            status_code=501,
            detail="PDF 解析或切片功能尚未实现，请完成 parse_pdf 和 chunk_document 方法",
        )
    except Exception:
        raise HTTPException(status_code=404, detail="文档不存在")
    return DocumentResponse(
        id=document.id,
        filename=document.filename,
        file_type=document.file_type,
        file_size=document.file_size,
        chunk_count=document.chunk_count,
        status=document.status,
        created_at=document.created_at,
    )
