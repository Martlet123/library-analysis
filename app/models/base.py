"""
基础模型类
"""

from datetime import datetime
from typing import Any, Dict
from sqlalchemy import Column, String, DateTime, Boolean, Integer
from sqlalchemy.orm import relationship, declared_attr

from app.database import Base


class TimestampMixin:
    """时间戳混入类，添加创建和更新时间"""

    created_at = Column(DateTime, default=datetime.now, comment="创建时间")
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now, comment="更新时间")


class SoftDeleteMixin:
    """软删除混入类"""

    is_active = Column(Boolean, default=True, comment="是否有效")


class BaseMixin:
    """基础功能混入类"""

    @declared_attr
    def id(cls):
        return Column(String(20), primary_key=True, comment="主键ID")


class BaseModel(TimestampMixin, SoftDeleteMixin, BaseMixin, Base):
    """基础模型类"""

    __abstract__ = True


def dict_to_model(cls, data: Dict[str, Any]):
    """将字典转换为模型实例

    Args:
        cls: 模型类
        data: 数据字典

    Returns:
        模型实例
    """
    valid_fields = [c.key for c in cls.__table__.columns]
    filtered_data = {k: v for k, v in data.items() if k in valid_fields}
    return cls(**filtered_data)


def model_to_dict(instance: Any, exclude: list = None) -> Dict[str, Any]:
    """将模型实例转换为字典

    Args:
        instance: 模型实例
        exclude: 需要排除的字段列表

    Returns:
        字典
    """
    exclude = exclude or []
    result = {}
    for column in instance.__table__.columns:
        if column.name not in exclude:
            value = getattr(instance, column.name)
            if hasattr(value, 'isoformat'):
                value = value.isoformat()
            result[column.name] = value
    return result
