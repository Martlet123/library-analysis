"""
工具函数模块

提供通用辅助函数
"""

from datetime import datetime
from typing import Any, Dict, List, Optional
import re


def format_date(date: datetime) -> str:
    """格式化日期为字符串

    Args:
        date: 日期时间对象

    Returns:
        格式化后的日期字符串 (YYYY-MM-DD)
    """
    return date.strftime("%Y-%m-%d")


def validate_email(email: str) -> bool:
    """验证邮箱格式

    Args:
        email: 邮箱地址

    Returns:
        是否为有效邮箱格式
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def calculate_age(birth_date: datetime) -> int:
    """计算年龄

    Args:
        birth_date: 出生日期

    Returns:
        年龄（整数）
    """
    today = datetime.today()
    return (
        today.year - birth_date.year
        - ((today.month, today.day) < (birth_date.month, birth_date.day))
    )


def paginate(items: List[Any], page: int, size: int) -> Dict[str, Any]:
    """分页处理

    Args:
        items: 待分页列表
        page: 页码
        size: 每页大小

    Returns:
        包含分页信息的字典
    """
    start = (page - 1) * size
    end = start + size
    return {
        "items": items[start:end],
        "total": len(items),
        "page": page,
        "size": size,
        "pages": (len(items) + size - 1) // size
    }
