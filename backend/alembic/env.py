"""Alembic environment configuration.

用于管理数据库迁移脚本。在线和离线模式均已配置。
"""
import sys
from pathlib import Path
from logging.config import fileConfig

from alembic import context
from sqlalchemy import engine_from_config, pool

# 将 backend 目录添加到 sys.path，确保可以导入项目模块
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

# Alembic Config 对象，提供 .ini 文件中的值
config = context.config

# 设置日志记录
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# 导入所有模型，确保 Base.metadata 包含全部表
from app.db.database import Base
from app.models import *  # noqa: F401, F403 — 导入所有模型以注册 metadata

target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """以"离线"模式运行迁移。

    仅生成 SQL 脚本，不连接数据库。需要提供 sqlalchemy.url。
    """
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """以"在线"模式运行迁移。

    连接数据库并执行迁移。
    """
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
