"""
数据库初始化脚本
"""

from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app.models.base import Base


def init_db():
    """初始化数据库"""
    # 创建所有表
    Base.metadata.create_all(bind=engine)
    print("数据库初始化完成")


if __name__ == "__main__":
    init_db()
