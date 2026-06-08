"""
Agent Prompt 模板

============================================
⚠️  核心学习模块：所有 Prompt 需要你手敲
============================================
"""

# TODO: 请你手敲定义 INTENT_CLASSIFICATION_PROMPT
# 要求 LLM 将用户意图分类为: knowledge_qa / order_lookup / ticket_create / ticket_lookup / fallback
# 并返回 JSON 格式: {"intent": "...", "confidence": 0.95, "reasoning": "..."}
#
# 参考模板：
# INTENT_CLASSIFICATION_PROMPT = """
# 你是 ServicePilot 智能客服助手，请分析以下用户消息的意图。
#
# 可选意图：
# - knowledge_qa: 用户询问知识库相关问题（产品使用、故障排查、文档查询等）
# - order_lookup: 用户想查询订单状态
# - ticket_create: 用户想创建新的支持工单
# - ticket_lookup: 用户想查询已有工单状态
# - fallback: 无法明确分类
#
# 请返回 JSON 格式：
# {"intent": "<意图>", "confidence": <0.0-1.0>, "reasoning": "<分类理由>"}
# """

INTENT_CLASSIFICATION_PROMPT = ""  # TODO: 请手敲

# TODO: 请你手敲定义 TOOL_CALLING_SYSTEM_PROMPT
# 要求 LLM 根据用户意图选择合适的工具，返回 function call 格式
#
# 参考模板：
# TOOL_CALLING_SYSTEM_PROMPT = """
# 你是 ServicePilot 智能客服助手，你可以使用以下工具来帮助用户：
#
# 可用工具：
# - search_knowledge_base: 搜索知识库
# - get_order_status: 查询订单状态
# - create_support_ticket: 创建支持工单
# - get_ticket_status: 查询工单状态
# - transfer_to_human: 转接人工客服
#
# 请根据用户需求选择合适的工具并提取参数。
# """

TOOL_CALLING_SYSTEM_PROMPT = ""  # TODO: 请手敲
