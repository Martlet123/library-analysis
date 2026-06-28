"""
管理接口API
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.api.deps import require_admin
from app.models.user import User
from app.utils.logger import logger

router = APIRouter(prefix="/api/admin", tags=["管理"])


@router.get("/stats")
def get_system_stats(
    current_user: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """获取系统统计信息（仅管理员）"""
    # 这里可以查询各种统计信息
    return {
        "total_students": 0,
        "total_books": 0,
        "total_records": 0,
        "active_borrows": 0
    }


@router.get("/logs")
def get_system_logs(
    current_user: User = Depends(require_admin),
    level: str = "INFO"
):
    """获取系统日志（仅管理员）"""
    # 这里应该从日志系统读取
    return {
        "logs": [],
        "level": level
    }
