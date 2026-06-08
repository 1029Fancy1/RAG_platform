"""
工单 API 路由 — 工单创建、查询和更新。
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.database import get_db
from app.schemas.ticket import (
    TicketCreateRequest,
    TicketUpdateRequest,
    TicketResponse,
)
from app.services.ticket_service import TicketService

router = APIRouter(prefix="/tickets")


@router.post("/", response_model=TicketResponse, status_code=201)
async def create_ticket(
    request: TicketCreateRequest,
    db: AsyncSession = Depends(get_db),
):
    """创建工单。"""
    ticket_service = TicketService(db)
    ticket = await ticket_service.create_ticket(
        title=request.title,
        description=request.description,
        priority=request.priority,
    )
    return TicketResponse(
        id=ticket.id,
        title=ticket.title,
        description=ticket.description,
        priority=ticket.priority,
        status=ticket.status,
        assignee=ticket.assignee,
        resolution=ticket.resolution,
        conversation_id=ticket.conversation_id,
        created_at=ticket.created_at,
        updated_at=ticket.updated_at,
    )


@router.get("/", response_model=list[TicketResponse])
async def list_tickets(
    page: int = Query(default=1, ge=1, description="页码"),
    page_size: int = Query(default=20, ge=1, le=100, description="每页条数"),
    status: str | None = Query(default=None, description="按状态筛选"),
    priority: str | None = Query(default=None, description="按优先级筛选"),
    db: AsyncSession = Depends(get_db),
):
    """获取工单列表（分页），支持按状态和优先级筛选。"""
    ticket_service = TicketService(db)
    tickets, _ = await ticket_service.get_tickets(
        page=page,
        page_size=page_size,
        status=status,
        priority=priority,
    )
    return [
        TicketResponse(
            id=t.id,
            title=t.title,
            description=t.description,
            priority=t.priority,
            status=t.status,
            assignee=t.assignee,
            resolution=t.resolution,
            conversation_id=t.conversation_id,
            created_at=t.created_at,
            updated_at=t.updated_at,
        )
        for t in tickets
    ]


@router.get("/{ticket_id}", response_model=TicketResponse)
async def get_ticket(
    ticket_id: str,
    db: AsyncSession = Depends(get_db),
):
    """获取单个工单详情。"""
    ticket_service = TicketService(db)
    try:
        ticket = await ticket_service.get_ticket(ticket_id)
    except Exception:
        raise HTTPException(status_code=404, detail="工单不存在")
    return TicketResponse(
        id=ticket.id,
        title=ticket.title,
        description=ticket.description,
        priority=ticket.priority,
        status=ticket.status,
        assignee=ticket.assignee,
        resolution=ticket.resolution,
        conversation_id=ticket.conversation_id,
        created_at=ticket.created_at,
        updated_at=ticket.updated_at,
    )


@router.patch("/{ticket_id}", response_model=TicketResponse)
async def update_ticket(
    ticket_id: str,
    request: TicketUpdateRequest,
    db: AsyncSession = Depends(get_db),
):
    """更新工单信息（状态、指派人、解决说明等）。"""
    ticket_service = TicketService(db)
    updates = request.model_dump(exclude_unset=True)
    try:
        ticket = await ticket_service.update_ticket(ticket_id, updates)
    except Exception:
        raise HTTPException(status_code=404, detail="工单不存在")
    return TicketResponse(
        id=ticket.id,
        title=ticket.title,
        description=ticket.description,
        priority=ticket.priority,
        status=ticket.status,
        assignee=ticket.assignee,
        resolution=ticket.resolution,
        conversation_id=ticket.conversation_id,
        created_at=ticket.created_at,
        updated_at=ticket.updated_at,
    )
