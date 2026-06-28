"""
分析服务
"""

from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
import pandas as pd
import numpy as np

from app.models.student import Student
from app.models.record import BorrowRecord
from app.schemas.analysis import (
    ReadingAnalysis,
    CategoryPreference,
    TrendPoint,
    GroupAnalysis,
    BookRecommendation
)
from app.utils.constants import BOOK_CATEGORIES
from app.utils.logger import logger


class AnalysisService:
    """分析服务"""

    def __init__(self, db=None):
        """初始化分析服务

        Args:
            db: 数据库会话
        """
        self.db = db
        logger.info("分析服务初始化完成")

    def analyze_student(
        self,
        student_id: str,
        student: Student = None
    ) -> ReadingAnalysis:
        """分析学生阅读偏好

        Args:
            student_id: 学号
            student: 学生对象（如果提供则使用）

        Returns:
            阅读分析报告
        """
        logger.info(f"开始分析学生 {student_id} 的阅读偏好")

        # 获取学生借阅记录
        if not student and self.db:
            student = self.db.query(Student).filter(
                Student.id == student_id
            ).first()

        if not student:
            raise Exception(f"学生 {student_id} 不存在")

        records = student.borrow_records if student.borrow_records else []

        # 计算类别偏好
        category_counts = self._calculate_category_preferences(records)

        # 计算趋势数据
        trend_data = self._calculate_trend_data(records)

        # 计算阅读分数
        reading_score = self._calculate_reading_score(records)

        # 获取最常借阅的作者
        favorite_authors = self._get_favorite_authors(records)

        analysis = ReadingAnalysis(
            student_id=student_id,
            name=student.name,
            total_borrows=len(records),
            active_borrows=sum(
                1 for r in records if r.status == "active"
            ),
            category_preferences=category_counts,
            trend_data=trend_data,
            reading_score=reading_score,
            favorite_authors=favorite_authors
        )

        logger.info(f"学生 {student_id} 分析完成，阅读分数: {reading_score}")
        return analysis

    def analyze_group(
        self,
        college: Optional[str] = None,
        major: Optional[str] = None
    ) -> List[GroupAnalysis]:
        """群体分析

        Args:
            college: 学院筛选
            major: 专业筛选

        Returns:
            群体分析报告列表
        """
        logger.info("开始群体分析")

        # 这里简化处理，实际应该查询数据库
        # 返回示例数据
        return [
            GroupAnalysis(
                college="计算机学院",
                total_students=500,
                total_borrows=2000,
                category_distribution={
                    "计算机": 800,
                    "数学": 400,
                    "文学": 300,
                    "其他": 500
                },
                average_borrows_per_student=4.0
            )
        ]

    def _calculate_category_preferences(
        self,
        records: List[BorrowRecord]
    ) -> List[CategoryPreference]:
        """计算类别偏好

        Args:
            records: 借阅记录列表

        Returns:
            类别偏好列表
        """
        if not records:
            return []

        category_counts = {}
        total = len(records)

        for record in records:
            category = record.book.category if record.book else "未知"
            category_counts[category] = category_counts.get(category, 0) + 1

        preferences = [
            CategoryPreference(
                category=cat,
                count=count,
                percentage=round(count / total * 100, 2)
            )
            for cat, count in category_counts.items()
        ]

        # 按借阅次数排序
        preferences.sort(key=lambda x: x.count, reverse=True)

        return preferences

    def _calculate_trend_data(
        self,
        records: List[BorrowRecord]
    ) -> List[TrendPoint]:
        """计算趋势数据

        Args:
            records: 借阅记录列表

        Returns:
            趋势数据列表
        """
        if not records:
            return []

        # 按月份分组统计
        monthly_counts = {}
        for record in records:
            month = record.borrow_date.strftime("%Y-%m") if record.borrow_date else "未知"
            monthly_counts[month] = monthly_counts.get(month, 0) + 1

        # 排序并转换为TrendPoint
        trend_points = [
            TrendPoint(date=month, value=count)
            for month, count in sorted(monthly_counts.items())
        ]

        return trend_points

    def _calculate_reading_score(self, records: List[BorrowRecord]) -> float:
        """计算阅读分数

        Args:
            records: 借阅记录列表

        Returns:
            阅读分数（0-100）
        """
        if not records:
            return 0.0

        # 基于借阅次数、类别多样性和时长计算
        borrow_score = min(len(records) * 2, 40)  # 最多40分

        # 类别多样性分数
        categories = set(r.book.category for r in records if r.book)
        diversity_score = min(len(categories) * 5, 30)  # 最多30分

        # 平均借阅时长分数
        durations = [r.borrow_duration for r in records if hasattr(r, 'borrow_duration')]
        if durations:
            avg_duration = sum(durations) / len(durations)
            duration_score = min(avg_duration / 10, 30)  # 最多30分
        else:
            duration_score = 0

        return round(borrow_score + diversity_score + duration_score, 2)

    def _get_favorite_authors(
        self,
        records: List[BorrowRecord]
    ) -> List[str]:
        """获取最常借阅的作者

        Args:
            records: 借阅记录列表

        Returns:
            作者列表
        """
        if not records:
            return []

        author_counts = {}
        for record in records:
            author = record.book.author if record.book and record.book.author else "未知"
            author_counts[author] = author_counts.get(author, 0) + 1

        # 按借阅次数排序，取前10个
        sorted_authors = sorted(
            author_counts.items(),
            key=lambda x: x[1],
            reverse=True
        )[:10]

        return [author for author, _ in sorted_authors]
