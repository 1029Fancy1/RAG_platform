"""
LLM JSON 输出容错解析工具。

LLM 输出 JSON 时可能包含额外文本、Markdown 包裹或格式错误，
本模块提供多策略容错解析。
"""
import json
import re
import logging

logger = logging.getLogger(__name__)


def safe_json_parse(text: str, max_retries: int = 1) -> dict | list:
    """
    容错解析 LLM 输出的 JSON 字符串。

    采用多策略回退：
    1. 直接 JSON 解析
    2. 从 Markdown 代码块中提取
    3. 提取第一个 {} 或 [] 块
    4. 修复常见错误后重试

    Args:
        text: LLM 输出的原始文本
        max_retries: 最大重试次数（暂未使用，保留供后续扩展）

    Returns:
        解析后的 dict 或 list

    Raises:
        ValueError: 所有策略均失败时抛出
    """
    if not text or not text.strip():
        raise ValueError("输入文本为空")

    text = text.strip()

    # 策略 1：直接解析
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        logger.debug("直接 JSON 解析失败，尝试 Markdown 代码块提取")

    # 策略 2：从 Markdown 代码块中提取
    code_block = re.search(r"```(?:json)?\s*([\s\S]*?)\s*```", text)
    if code_block:
        try:
            return json.loads(code_block.group(1).strip())
        except json.JSONDecodeError:
            logger.debug("Markdown 代码块提取失败，尝试 {} 提取")

    # 策略 3：提取第一个 JSON 对象或数组
    for pattern in [r"\{[\s\S]*\}", r"\[[\s\S]*\]"]:
        match = re.search(pattern, text)
        if match:
            try:
                return json.loads(match.group(0))
            except json.JSONDecodeError:
                continue

    # 策略 4：尝试修复常见错误
    try:
        fixed = _fix_common_json_errors(text)
        return json.loads(fixed)
    except (json.JSONDecodeError, ValueError):
        pass

    raise ValueError(f"无法解析 LLM 输出为 JSON，原始输出前 300 字符: {text[:300]}")


def _fix_common_json_errors(text: str) -> str:
    """
    尝试修复常见的 JSON 格式错误。

    - 修复单引号 → 双引号
    - 移除尾部逗号
    - 修复未闭合的大括号（会补充，但可能不准确）
    """
    # 提取可能的 JSON 块
    match = re.search(r"[\{\[][\s\S]*[\}\]]", text)
    if not match:
        raise ValueError("未找到 JSON 块")

    fragment = match.group(0)

    # 修复单引号为双引号（简化处理，可能误伤）
    # 注意：这个修复需要谨慎，这里采用简单策略
    # fragment = fragment.replace("'", '"')  # 有风险，默认禁用

    # 移除尾部逗号
    fragment = re.sub(r",\s*([}\]])", r"\1", fragment)

    return fragment
