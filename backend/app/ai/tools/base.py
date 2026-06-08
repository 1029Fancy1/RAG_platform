"""工具基类。"""
from abc import ABC, abstractmethod
from dataclasses import dataclass, field


@dataclass
class ToolDefinition:
    """工具定义（用于 LLM Tool Calling）。"""
    name: str
    description: str
    parameters: dict  # JSON Schema for parameters


class BaseTool(ABC):
    """工具抽象基类。"""

    @property
    @abstractmethod
    def definition(self) -> ToolDefinition:
        """返回工具的定义信息。"""
        ...

    @abstractmethod
    async def execute(self, **kwargs) -> dict:
        """执行工具逻辑。"""
        ...
