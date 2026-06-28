"""
借阅记录Schema
"""

from typing import Optional
from datetime import datetime, date
from pydantic import BaseModel, Field


class BorrowRecordBase(BaseModel):
    """借阅记录基础Schema"""
    student_id: str = Field(..., description="学号")
    book_id: str = Field(..., description="图书ID")
    borrow_date: date = Field(..., description="借阅日期")
    due_date: date = Field(..., description="应还日期")
    renew_count: int = Field(default=0, description="续借次数")
    status: str = Field(default="active", description="借阅状态")


class BorrowRecordCreate(BorrowRecordBase):
    """创建借阅记录Schema"""
    return_date: Optional[date] = None


class BorrowRecordUpdate(BaseModel):
    """更新借阅记录Schema"""
    return_date: Optional[date] = None
    renew_count: Optional[int] = None
    status: Optional[str] = None


class BorrowRecordResponse(BorrowRecordBase):
    """借阅记录响应Schema"""
    id: str
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    is_active: bool = True
    student: Optional[dict] = None
    book: Optional[dict] = None

    class Config:
        from_attributes = True
