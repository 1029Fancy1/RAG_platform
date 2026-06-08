"""Agent Fallback 处理模块。"""
import logging

logger = logging.getLogger(__name__)


async def handle_fallback(reason: str = "unknown") -> dict:
    """处理 Agent 执行失败时的 fallback 逻辑。"""
    logger.warning(f"Agent fallback triggered: {reason}")
    return {
        "status": "fallback",
        "reply": "抱歉，我暂时无法处理您的请求。正在为您转接人工客服，请稍候...",
        "reason": reason,
    }
