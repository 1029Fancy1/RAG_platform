"""
数据访问层 — Repository 模式封装所有数据库操作。
"""
from app.repositories.base import BaseRepository
from app.repositories.conversation import ConversationRepository
from app.repositories.message import MessageRepository
from app.repositories.document import DocumentRepository
from app.repositories.ticket import TicketRepository
from app.repositories.order import OrderRepository
from app.repositories.benchmark import BenchmarkRepository

__all__ = [
    "BaseRepository",
    "ConversationRepository",
    "MessageRepository",
    "DocumentRepository",
    "TicketRepository",
    "OrderRepository",
    "BenchmarkRepository",
]
