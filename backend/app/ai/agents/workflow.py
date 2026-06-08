"""
Agent Workflow — 可控状态机编排

============================================
⚠️  核心学习模块：所有方法需要你手敲实现
============================================

本文件实现 Agent 的核心工作流：
- classify_intent: 意图分类
- route_by_intent: 意图路由
- execute_tool: 工具执行
- run: 完整 Agent 流程

每个方法下方都有注释形式的参考实现，请对照手敲。

设计说明：
MVP 阶段使用简单状态机而非 LangGraph，原因：
1. 状态机路径可控，不会出现 Agent 循环调用
2. 便于调试和评测
3. 后续可升级到 LangGraph
"""
import logging
from app.ai.llms.base import BaseLLMProvider

logger = logging.getLogger(__name__)


class AgentWorkflow:
    """可控状态机 Agent 工作流。"""

    VALID_INTENTS = ["knowledge_qa", "order_lookup", "ticket_create", "ticket_lookup", "fallback"]

    def __init__(self, llm_provider: BaseLLMProvider):
        self.llm = llm_provider
        # 工具注册表
        self.tools = {}  # TODO: 在 run 方法中初始化工具

    async def classify_intent(self, user_message: str, chat_history: list[dict] | None = None) -> dict:
        """
        TODO: 请你手敲实现意图分类逻辑。

        实现目标：
        1. 构建意图分类 Prompt（使用 INTENT_CLASSIFICATION_PROMPT）
        2. 调用 LLM 分析用户意图
        3. 返回分类结果：{"intent": str, "confidence": float, "reasoning": str}
        4. 确保 intent 在 VALID_INTENTS 列表中

        输入：
        - user_message: 用户消息
        - chat_history: 历史对话（可选，用于上下文理解）

        输出：
        - dict: {"intent": str, "confidence": float, "reasoning": str}

        注意：
        - 使用 safe_json_parse 容错解析 LLM 输出
        - 如果解析失败，fallback 为 "knowledge_qa"

        参考实现如下，请对照手敲，不要直接取消注释：

        # from app.ai.agents.prompts import INTENT_CLASSIFICATION_PROMPT
        # from app.core.json_parser import safe_json_parse
        #
        # messages = [
        #     {"role": "system", "content": INTENT_CLASSIFICATION_PROMPT},
        # ]
        # if chat_history:
        #     messages.extend(chat_history[-4:])
        # messages.append({"role": "user", "content": user_message})
        #
        # try:
        #     result = await self.llm.chat_with_json(messages)
        #     intent = result.get("intent", "fallback")
        #     if intent not in self.VALID_INTENTS:
        #         intent = "fallback"
        #     return {
        #         "intent": intent,
        #         "confidence": result.get("confidence", 0.0),
        #         "reasoning": result.get("reasoning", ""),
        #     }
        # except Exception as e:
        #     logger.warning(f"意图分类失败，fallback: {e}")
        #     return {"intent": "fallback", "confidence": 0.0, "reasoning": str(e)}
        """
        raise NotImplementedError("请根据 TODO 手敲 classify_intent 方法")

    def route_by_intent(self, intent: str) -> str:
        """
        TODO: 请你手敲实现意图路由逻辑。

        实现目标：
        1. 根据意图返回对应的处理分支名称
        2. 路由规则：
           - knowledge_qa → "rag"
           - order_lookup → "tool:get_order_status"
           - ticket_create → "tool:create_support_ticket"
           - ticket_lookup → "tool:get_ticket_status"
           - fallback → "transfer_to_human"

        输入：
        - intent: 分类结果中的 intent 字符串

        输出：
        - str: 路由目标，格式为 "rag" 或 "tool:{tool_name}" 或 "transfer_to_human"

        参考实现如下，请对照手敲，不要直接取消注释：

        # route_map = {
        #     "knowledge_qa": "rag",
        #     "order_lookup": "tool:get_order_status",
        #     "ticket_create": "tool:create_support_ticket",
        #     "ticket_lookup": "tool:get_ticket_status",
        #     "fallback": "transfer_to_human",
        # }
        # return route_map.get(intent, "transfer_to_human")
        """
        raise NotImplementedError("请根据 TODO 手敲 route_by_intent 方法")

    async def execute_tool(self, tool_name: str, tool_input: dict) -> dict:
        """
        TODO: 请你手敲实现工具执行逻辑。

        实现目标：
        1. 从工具注册表中查找工具
        2. 调用工具的 execute 方法
        3. 处理工具执行异常
        4. 记录日志

        输入：
        - tool_name: 工具名称
        - tool_input: 工具输入参数

        输出：
        - dict: {"success": bool, "data": ..., "error": str | None}

        参考实现如下，请对照手敲，不要直接取消注释：

        # tool = self.tools.get(tool_name)
        # if tool is None:
        #     return {"success": False, "data": None, "error": f"未知工具: {tool_name}"}
        # try:
        #     result = await tool.execute(**tool_input)
        #     return {"success": True, "data": result, "error": None}
        # except Exception as e:
        #     logger.error(f"工具执行失败 [{tool_name}]: {e}")
        #     return {"success": False, "data": None, "error": str(e)}
        """
        raise NotImplementedError("请根据 TODO 手敲 execute_tool 方法")

    async def run(self, user_message: str, conversation_id: str, db_session=None) -> dict:
        """
        TODO: 请你手敲实现完整 Agent 编排流程。

        实现目标：
        1. 输入校验（检查 user_message 是否为空）
        2. 意图分类 (classify_intent)
        3. 意图路由 (route_by_intent)
        4. 工具执行或 RAG 调用
        5. 格式化最终回复
        6. 保存 Agent Trace
        7. 返回完整结果

        输入：
        - user_message: 用户消息
        - conversation_id: 会话 ID
        - db_session: 数据库 Session（用于 Agent Trace 记录）

        输出：
        - dict: {
            "reply": str,           # 最终回复文本
            "intent": str,          # 识别的意图
            "route": str,           # 路由到的分支
            "tool_name": str|None,  # 调用的工具名
            "tool_result": dict|None,  # 工具返回结果
            "sources": list|None,   # 引用的来源（仅 RAG 分支）
            "latency_ms": int,      # 总耗时
            "traced": bool,         # 是否已保存 Trace
          }

        参考实现如下，请对照手敲，不要直接取消注释：

        # import time
        # start_time = time.time()
        #
        # # 1. 输入校验
        # if not user_message or not user_message.strip():
        #     return {"reply": "请输入您的问题。", "intent": None, ...}
        #
        # # 2. 意图分类
        # intent_result = await self.classify_intent(user_message)
        # intent = intent_result["intent"]
        #
        # # 3. 路由
        # route = self.route_by_intent(intent)
        #
        # # 4. 执行
        # if route == "rag":
        #     # 调用 RAG Pipeline
        #     from app.ai.rag.pipeline import RAGPipeline
        #     rag = RAGPipeline(self.llm)
        #     rag_result = await rag.answer_with_rag(user_message)
        #     reply = rag_result["answer"]
        #     sources = rag_result.get("sources")
        #     tool_name = None
        #     tool_result = None
        # elif route.startswith("tool:"):
        #     tool_name = route.split(":", 1)[1]
        #     tool_result = await self.execute_tool(tool_name, {"query": user_message})
        #     reply = tool_result.get("data", {}).get("reply", "操作完成")
        #     sources = None
        # else:  # transfer_to_human
        #     reply = "正在为您转接人工客服，请稍候..."
        #     tool_name = "transfer_to_human"
        #     tool_result = {"status": "transferred"}
        #     sources = None
        #
        # # 5. Trace 记录
        # elapsed_ms = int((time.time() - start_time) * 1000)
        # # 保存到 agent_traces 表（需要 db_session）
        # traced = False
        # if db_session:
        #     # trace = AgentTrace(...)
        #     # db_session.add(trace)
        #     traced = True
        #
        # return {
        #     "reply": reply,
        #     "intent": intent,
        #     "route": route,
        #     "tool_name": tool_name,
        #     "tool_result": tool_result,
        #     "sources": sources,
        #     "latency_ms": elapsed_ms,
        #     "traced": traced,
        # }
        """
        raise NotImplementedError("请根据 TODO 手敲 run 方法")
