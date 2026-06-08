"""Abstract LLM Provider base class."""

from abc import ABC, abstractmethod


class BaseLLMProvider(ABC):
    @abstractmethod
    async def chat(self, messages: list[dict], **kwargs) -> str:
        """发送聊天请求，返回文本回复。"""
        ...

    @abstractmethod
    async def chat_with_json(self, messages: list[dict], **kwargs) -> dict:
        """发送聊天请求，返回 JSON 格式回复。"""
        ...
