"""
DeepSeek LLM Provider

基于 OpenAI 兼容接口调用 DeepSeek API。
使用 OpenAI-compatible client (openai.AsyncOpenAI) 进行异步调用。
"""
import json
import logging
from typing import Any

from openai import AsyncOpenAI

from app.ai.llms.base import BaseLLMProvider
from app.core.config import settings

logger = logging.getLogger(__name__)


class DeepSeekProvider(BaseLLMProvider):
    """DeepSeek LLM Provider — 通过 OpenAI 兼容接口调用 DeepSeek API。"""

    def __init__(self, api_key: str | None = None, base_url: str | None = None):
        self.api_key = api_key or settings.deepseek_api_key
        self.base_url = base_url or settings.deepseek_base_url
        self.model = settings.model_name

        if not self.api_key:
            logger.warning("DEEPSEEK_API_KEY not set — DeepSeekProvider will fail at runtime")

        self.client = AsyncOpenAI(
            api_key=self.api_key,
            base_url=self.base_url,
        )

    async def chat(self, messages: list[dict], **kwargs) -> str:
        """发送聊天请求，返回文本回复。

        Args:
            messages: OpenAI 格式的消息列表 [{"role": "...", "content": "..."}, ...]
            **kwargs: 传递给 API 的额外参数 (temperature, max_tokens 等)

        Returns:
            str: LLM 返回的文本内容
        """
        model = kwargs.pop("model", self.model)
        temperature = kwargs.pop("temperature", 0.7)
        max_tokens = kwargs.pop("max_tokens", 2048)

        try:
            response = await self.client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens,
                **kwargs,
            )
            content = response.choices[0].message.content
            return content.strip() if content else ""
        except Exception as e:
            logger.error(f"DeepSeek chat API error: {e}")
            raise

    async def chat_with_json(self, messages: list[dict], **kwargs) -> dict:
        """发送聊天请求，返回 JSON 格式回复。

        强制要求 LLM 返回 JSON 格式，并使用 safe_json_parse 容错解析。

        Args:
            messages: OpenAI 格式的消息列表
            **kwargs: 传递给 API 的额外参数

        Returns:
            dict: 解析后的 JSON 对象
        """
        from app.core.json_parser import safe_json_parse

        # 在 system prompt 末尾追加 JSON 格式要求
        system_message = None
        for msg in messages:
            if msg.get("role") == "system":
                system_message = msg
                break

        if system_message:
            original_content = system_message.get("content", "")
            system_message["content"] = (
                f"{original_content}\n\n"
                "IMPORTANT: You MUST respond with valid JSON only. "
                "No markdown, no code fences, no extra text. Just the JSON object."
            )
        else:
            messages.insert(0, {
                "role": "system",
                "content": "You MUST respond with valid JSON only. No markdown, no code fences, no extra text.",
            })

        model = kwargs.pop("model", self.model)
        temperature = kwargs.pop("temperature", 0.3)  # 更低温度以获得更稳定的 JSON
        max_tokens = kwargs.pop("max_tokens", 2048)

        try:
            response = await self.client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens,
                **kwargs,
            )
            content = response.choices[0].message.content
            return safe_json_parse(content) if content else {}
        except Exception as e:
            logger.error(f"DeepSeek chat_with_json API error: {e}")
            raise

    def __repr__(self) -> str:
        return f"DeepSeekProvider(model={self.model}, base_url={self.base_url})"
