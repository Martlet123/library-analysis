"""
学生Schema
"""

from typing import List, Optional
from datetime import datetime
from pydantic import BaseModel, Field


class StudentBase(BaseModel):
    """学生基础Schema"""
    name: str = Field(..., min_length=1, max_length=50, description="姓名")
    gender: Optional[str] = Field(None, description="性别")
    college: Optional[str] = Field(None, description="学院")
    major: Optional[str] = Field(None, description="专业")
    class_: Optional[str] = Field(None, description="班级")
    enrollment_year: Optional[int] = Field(None, description="入学年份")


class StudentCreate(StudentBase):
    """创建学生Schema"""
    id: str = Field(..., min_length=1, max_length=20, description="学号")


class StudentUpdate(BaseModel):
    """更新学生Schema"""
    name: Optional[str] = Field(None, min_length=1, max_length=50)
    gender: Optional[str] = None
    college: Optional[str] = None
    major: Optional[str] = None
    class_: Optional[str] = None
    enrollment_year: Optional[int] = None


class StudentResponse(StudentBase):
    """学生响应Schema"""
    id: str
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    is_active: bool = True

    class Config:
        from_attributes = True
