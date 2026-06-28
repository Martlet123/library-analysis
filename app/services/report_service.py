"""
报告服务
"""

from typing import Dict, Any, Optional
from datetime import datetime

from app.utils.logger import logger


class ReportService:
    """报告服务"""

    def __init__(self):
        """初始化报告服务"""
        logger.info("报告服务初始化完成")

    def generate_reading_report(
        self,
        student_id: str,
        analysis_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """生成阅读报告

        Args:
            student_id: 学号
            analysis_data: 分析数据

        Returns:
            报告数据
        """
        logger.info(f"生成学生 {student_id} 的阅读报告")

        report = {
            "title": f"{student_id} 的阅读报告",
            "generated_at": datetime.now().isoformat(),
            "summary": {
                "total_borrows": analysis_data.get("total_borrows", 0),
                "reading_score": analysis_data.get("reading_score", 0),
                "favorite_category": analysis_data.get(
                    "favorite_category", "未知"
                ),
                "reading_level": self._calculate_reading_level(
                    analysis_data.get("reading_score", 0)
                )
            },
            "recommendations": analysis_data.get("recommendations", []),
            "statistics": analysis_data.get("statistics", {}),
            "charts": analysis_data.get("charts", {})
        }

        return report

    def generate_group_report(
        self,
        group_name: str,
        group_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """生成群体报告

        Args:
            group_name: 群体名称（如学院）
            group_data: 群体数据

        Returns:
            报告数据
        """
        logger.info(f"生成群体 {group_name} 的报告")

        report = {
            "title": f"{group_name} 阅读报告",
            "generated_at": datetime.now().isoformat(),
            "total_members": group_data.get("total_members", 0),
            "total_borrows": group_data.get("total_borrows", 0),
            "category_distribution": group_data.get(
                "category_distribution", {}
            ),
            "top_books": group_data.get("top_books", []),
            "trends": group_data.get("trends", {})
        }

        return report

    def _calculate_reading_level(self, score: float) -> str:
        """根据阅读分数计算阅读等级

        Args:
            score: 阅读分数

        Returns:
            阅读等级
        """
        if score >= 80:
            return "优秀"
        elif score >= 60:
            return "良好"
        elif score >= 40:
            return "中等"
        else:
            return "待提高"
