"""
业务工具集

============================================
⚠️  核心学习模块：所有工具需要你手敲实现
============================================

包含以下工具：
- search_knowledge_base: 知识库搜索
- get_order_status: 订单状态查询
- create_support_ticket: 创建工单
- get_ticket_status: 工单状态查询
- transfer_to_human: 转人工

每个工具的 execute 方法下方都有注释形式的参考实现，请对照手敲。
"""
import logging
from app.ai.tools.base import BaseTool, ToolDefinition

logger = logging.getLogger(__name__)


class SearchKnowledgeBaseTool(BaseTool):
    """知识库搜索工具。"""

    @property
    def definition(self) -> ToolDefinition:
        return ToolDefinition(
            name="search_knowledge_base",
            description="在知识库中搜索相关文档内容",
            parameters={
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "搜索关键词或问题"},
                },
                "required": ["query"],
            },
        )

    async def execute(self, query: str, **kwargs) -> dict:
        """
        TODO: 请你手敲实现知识库搜索工具。

        实现目标：
        1. 接收 query 参数
        2. 调用 RAG Pipeline 的 retrieve 方法
        3. 返回检索到的文档片段
        4. 如果无结果，返回空列表和友好提示

        输入：
        - query: 搜索关键词

        输出：
        - dict: {"success": bool, "chunks": list[dict], "message": str}

        参考实现如下，请对照手敲，不要直接取消注释：

        # from app.ai.rag.pipeline import RAGPipeline
        # from app.ai.llms.deepseek import DeepSeekProvider
        #
        # try:
        #     llm = DeepSeekProvider()
        #     rag = RAGPipeline(llm)
        #     chunks = await rag.retrieve(query, top_k=5)
        #     if not chunks:
        #         return {
        #             "success": True,
        #             "chunks": [],
        #             "message": "未找到相关内容，建议转人工客服",
        #         }
        #     return {"success": True, "chunks": chunks, "message": f"找到 {len(chunks)} 条相关内容"}
        # except Exception as e:
        #     return {"success": False, "chunks": [], "message": f"搜索失败: {str(e)}"}
        """
        raise NotImplementedError("请根据 TODO 手敲 SearchKnowledgeBaseTool.execute")


class GetOrderStatusTool(BaseTool):
    """订单状态查询工具。"""

    @property
    def definition(self) -> ToolDefinition:
        return ToolDefinition(
            name="get_order_status",
            description="根据订单号查询订单状态",
            parameters={
                "type": "object",
                "properties": {
                    "order_id": {"type": "string", "description": "订单号"},
                },
                "required": ["order_id"],
            },
        )

    async def execute(self, order_id: str, **kwargs) -> dict:
        """
        TODO: 请你手敲实现订单查询工具。

        实现目标：
        1. 接收 order_id 参数
        2. 查询 orders_mock 表
        3. 返回订单详情或"订单不存在"提示

        输入：order_id (str)
        输出：{"success": bool, "order": dict|None, "message": str}

        参考实现如下，请对照手敲，不要直接取消注释：

        # from app.db.database import async_session_factory
        # from app.repositories.order import OrderRepository
        #
        # async with async_session_factory() as db:
        #     repo = OrderRepository(db)
        #     order = await repo.get_by_order_number(order_id)
        #     if order is None:
        #         return {
        #             "success": False,
        #             "order": None,
        #             "message": f"订单 {order_id} 不存在，请核实订单号",
        #         }
        #     return {
        #         "success": True,
        #         "order": {
        #             "order_number": order.order_number,
        #             "status": order.status,
        #             "customer_name": order.customer_name,
        #             "total_amount": float(order.total_amount),
        #         },
        #         "message": f"订单 {order_id} 当前状态: {order.status}",
        #     }
        """
        raise NotImplementedError("请根据 TODO 手敲 GetOrderStatusTool.execute")


class CreateSupportTicketTool(BaseTool):
    """创建工单工具。"""

    @property
    def definition(self) -> ToolDefinition:
        return ToolDefinition(
            name="create_support_ticket",
            description="创建新的支持工单",
            parameters={
                "type": "object",
                "properties": {
                    "title": {"type": "string", "description": "工单标题"},
                    "description": {"type": "string", "description": "工单描述"},
                    "priority": {"type": "string", "enum": ["low", "medium", "high"], "default": "medium"},
                },
                "required": ["title", "description"],
            },
        )

    async def execute(self, title: str, description: str, priority: str = "medium", conversation_id: str | None = None, **kwargs) -> dict:
        """
        TODO: 请你手敲实现工单创建工具。

        实现目标：
        1. 接收工单参数
        2. 创建工单记录
        3. 返回工单 ID 和状态

        输入：title, description, priority, conversation_id
        输出：{"success": bool, "ticket_id": str|None, "status": str, "message": str}

        参考实现如下，请对照手敲，不要直接取消注释：

        # from app.db.database import async_session_factory
        # from app.services.ticket_service import TicketService
        # async with async_session_factory() as db:
        #     service = TicketService()
        #     ticket = await service.create_ticket(db, conversation_id, title, description, priority)
        #     return {
        #         "success": True,
        #         "ticket_id": ticket.id,
        #         "status": ticket.status,
        #         "message": f"工单 {ticket.id} 已创建",
        #     }
        """
        raise NotImplementedError("请根据 TODO 手敲 CreateSupportTicketTool.execute")


class GetTicketStatusTool(BaseTool):
    """工单状态查询工具。"""

    @property
    def definition(self) -> ToolDefinition:
        return ToolDefinition(
            name="get_ticket_status",
            description="查询已有工单的当前状态",
            parameters={
                "type": "object",
                "properties": {
                    "ticket_id": {"type": "string", "description": "工单号"},
                },
                "required": ["ticket_id"],
            },
        )

    async def execute(self, ticket_id: str, **kwargs) -> dict:
        """
        TODO: 请你手敲实现工单查询工具。

        实现目标：
        1. 接收 ticket_id 参数
        2. 查询工单表
        3. 返回工单详情

        输入：ticket_id (str)
        输出：{"success": bool, "ticket": dict|None, "message": str}

        参考实现如下，请对照手敲，不要直接取消注释：

        # from app.db.database import async_session_factory
        # from app.repositories.ticket import TicketRepository
        # async with async_session_factory() as db:
        #     repo = TicketRepository(db)
        #     ticket = await repo.get_by_id(Ticket, ticket_id)
        #     if ticket is None:
        #         return {"success": False, "ticket": None, "message": f"工单 {ticket_id} 不存在"}
        #     return {
        #         "success": True,
        #         "ticket": {"id": ticket.id, "title": ticket.title, "status": ticket.status, "priority": ticket.priority},
        #         "message": f"工单 {ticket_id} 状态: {ticket.status}",
        #     }
        """
        raise NotImplementedError("请根据 TODO 手敲 GetTicketStatusTool.execute")


class TransferToHumanTool(BaseTool):
    """转人工工具。"""

    @property
    def definition(self) -> ToolDefinition:
        return ToolDefinition(
            name="transfer_to_human",
            description="将当前对话转接给人工客服",
            parameters={
                "type": "object",
                "properties": {
                    "reason": {"type": "string", "description": "转接原因"},
                },
                "required": ["reason"],
            },
        )

    async def execute(self, reason: str, **kwargs) -> dict:
        """
        TODO: 请你手敲实现转人工工具。

        实现目标：
        1. 接收转接原因
        2. 返回转接状态和排队信息

        输入：reason (str)
        输出：{"success": bool, "status": str, "queue_position": int, "estimated_wait": str, "message": str}

        参考实现如下，请对照手敲，不要直接取消注释：

        # return {
        #     "success": True,
        #     "status": "transferred",
        #     "queue_position": 1,
        #     "estimated_wait": "约 2 分钟",
        #     "message": "已为您转接人工客服，请稍候...",
        # }
        """
        raise NotImplementedError("请根据 TODO 手敲 TransferToHumanTool.execute")
