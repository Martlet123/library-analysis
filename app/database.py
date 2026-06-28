"""
数据库连接模块

提供数据库会话管理和基础连接配置
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from app.config import settings
import os

# 测试环境使用测试数据库
if os.getenv("TESTING") == "1":
    db_url = settings.TEST_DATABASE_URL
else:
    db_url = settings.DATABASE_URL

# 创建数据库引擎
engine = create_engine(
    db_url,
    pool_size=10,
    max_overflow=20,
    pool_pre_ping=True,
)

# 创建会话工厂
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    """SQLAlchemy基类"""
    pass


def get_db():
    """获取数据库会话的依赖注入函数"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
