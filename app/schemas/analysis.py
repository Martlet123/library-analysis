"""
分析结果Schema
"""

from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field


class CategoryPreference(BaseModel):
    """类别偏好"""
    category: str = Field(..., description="图书分类")
    count: int = Field(..., description="借阅次数")
    percentage: float = Field(..., description="占比百分比")


class TrendPoint(BaseModel):
    """趋势点"""
    date: str = Field(..., description="日期")
    value: int = Field(..., description="数值")


class ReadingAnalysis(BaseModel):
    """阅读分析报告"""
    student_id: str = Field(..., description="学号")
    name: Optional[str] = Field(None, description="姓名")
    total_borrows: int = Field(..., description="总借阅次数")
    active_borrows: int = Field(..., description="活跃借阅次数")
    category_preferences: List[CategoryPreference] = Field(
        default_factory=list,
        description="类别偏好"
    )
    trend_data: List[TrendPoint] = Field(
        default_factory=list,
        description="趋势数据"
    )
    reading_score: Optional[float] = Field(None, description="阅读分数")
    favorite_authors: List[str] = Field(
        default_factory=list,
        description=" favorite authors"
    )

    class Config:
        from_attributes = True


class GroupAnalysis(BaseModel):
    """群体分析报告"""
    college: str = Field(..., description="学院")
    total_students: int = Field(..., description="学生总数")
    total_borrows: int = Field(..., description="总借阅次数")
    category_distribution: Dict[str, int] = Field(
        default_factory=dict,
        description="分类分布"
    )
    average_borrows_per_student: float = Field(
        default=0.0,
        description="生均借阅次数"
    )

    class Config:
        from_attributes = True


class BookRecommendation(BaseModel):
    """图书推荐"""
    book_id: str = Field(..., description="图书ID")
    title: str = Field(..., description="书名")
    author: Optional[str] = Field(None, description="作者")
    category: Optional[str] = Field(None, description="分类")
    score: float = Field(..., description="推荐分数")
    reason: str = Field(..., description="推荐原因")

    class Config:
        from_attributes = True
