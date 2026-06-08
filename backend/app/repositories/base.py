"""
通用异步 Repository 基类。

提供标准的 CRUD 操作，所有具体 Repository 继承此类。
"""
from typing import Any, TypeVar, Generic

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import DeclarativeBase

ModelType = TypeVar("ModelType", bound=DeclarativeBase)


class BaseRepository(Generic[ModelType]):
    """异步 CRUD Repository 基类。"""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, model_class: type[ModelType], id: str) -> ModelType | None:
        """根据主键 ID 获取单条记录。"""
        result = await self.db.execute(select(model_class).where(model_class.id == id))
        return result.scalar_one_or_none()

    async def get_all(self, model_class: type[ModelType], skip: int = 0, limit: int = 100) -> list[ModelType]:
        """获取分页记录列表。"""
        result = await self.db.execute(
            select(model_class).offset(skip).limit(limit)
        )
        return list(result.scalars().all())

    async def create(self, model_instance: ModelType) -> ModelType:
        """创建单条记录。"""
        self.db.add(model_instance)
        await self.db.flush()
        await self.db.refresh(model_instance)
        return model_instance

    async def update(self, model_instance: ModelType, updates: dict[str, Any]) -> ModelType:
        """更新单条记录。"""
        for key, value in updates.items():
            setattr(model_instance, key, value)
        await self.db.flush()
        await self.db.refresh(model_instance)
        return model_instance

    async def delete(self, model_instance: ModelType) -> None:
        """删除单条记录。"""
        await self.db.delete(model_instance)
        await self.db.flush()

    async def count(self, model_class: type[ModelType]) -> int:
        """统计记录总数。"""
        result = await self.db.execute(select(func.count()).select_from(model_class))
        return result.scalar_one()
