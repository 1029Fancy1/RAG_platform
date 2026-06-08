"""
Pydantic v2 模型层 — 请求 / 响应 Schema。
"""
from app.schemas.common import PaginationParams, PaginatedResponse, ErrorResponse, HealthResponse
from app.schemas.chat import ChatRequest, ChatResponse, ConversationResponse, MessageResponse
from app.schemas.document import DocumentUploadResponse, DocumentResponse, DocumentListResponse
from app.schemas.ticket import TicketCreateRequest, TicketUpdateRequest, TicketResponse, TicketListResponse
from app.schemas.order import OrderItemSchema, OrderResponse
from app.schemas.benchmark import BenchmarkRunRequest, BenchmarkRunResponse, BenchmarkResultResponse

__all__ = [
    # common
    "PaginationParams",
    "PaginatedResponse",
    "ErrorResponse",
    "HealthResponse",
    # chat
    "ChatRequest",
    "ChatResponse",
    "ConversationResponse",
    "MessageResponse",
    # document
    "DocumentUploadResponse",
    "DocumentResponse",
    "DocumentListResponse",
    # ticket
    "TicketCreateRequest",
    "TicketUpdateRequest",
    "TicketResponse",
    "TicketListResponse",
    # order
    "OrderItemSchema",
    "OrderResponse",
    # benchmark
    "BenchmarkRunRequest",
    "BenchmarkRunResponse",
    "BenchmarkResultResponse",
]
