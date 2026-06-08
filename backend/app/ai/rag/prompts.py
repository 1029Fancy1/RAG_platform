"""
RAG Prompt 模板

============================================
⚠️  核心学习模块：所有 Prompt 需要你手敲
============================================

每个 Prompt 下方都有注释形式的参考实现，请对照手敲。
"""

# TODO: 请你手敲定义 RAG_SYSTEM_PROMPT

# 实现目标：
# 1. 定义系统角色（你是 ServicePilot 智能客服助手）
# 2. 要求基于上下文回答
# 3. 要求引用来源编号
# 4. 不知道时明确说不知道
#
# 参考模板：
# RAG_SYSTEM_PROMPT = """
# 你是 ServicePilot 智能客服助手，请基于以下知识库内容回答用户问题。
#
# 规则：
# 1. 仅基于提供的上下文回答，不要编造信息。
# 2. 引用上下文时使用 [编号] 标注来源。
# 3. 如果上下文不包含答案，请回答"根据现有知识库，我无法回答此问题，建议联系人工客服。"
# 4. 回答应简洁、专业、准确。
#
# 上下文：
# {context}
# """

RAG_SYSTEM_PROMPT = ""  # TODO: 请手敲填写完整的 System Prompt

# TODO: 请你手敲定义 ANSWER_WITH_CITATION_PROMPT
# 参考模板：要求回答时在末尾列出引用来源
# ANSWER_WITH_CITATION_PROMPT = """
# ...你的 Prompt 内容...
# """

ANSWER_WITH_CITATION_PROMPT = ""  # TODO: 请手敲填写
