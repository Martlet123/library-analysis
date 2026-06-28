"""
报告服务测试

测试 ReportService 的报告生成功能
"""

import pytest
from datetime import datetime

from app.services.report_service import ReportService


class TestGenerateReadingReport:
    def test_generate_reading_report_returns_dict(self):
        """返回字典结构"""
        service = ReportService()
        data = {"total_borrows": 50, "reading_score": 85.5}
        result = service.generate_reading_report("2021001", data)
        assert isinstance(result, dict)

    def test_report_has_required_fields(self):
        """包含必要字段"""
        service = ReportService()
        data = {"total_borrows": 30, "reading_score": 75.0}
        result = service.generate_reading_report("2021001", data)
        assert "title" in result
        assert "generated_at" in result
        assert "summary" in result
        assert "recommendations" in result
        assert "statistics" in result
        assert "charts" in result

    def test_report_contains_student_id(self):
        """包含学生ID"""
        service = ReportService()
        data = {"total_borrows": 10, "reading_score": 60.0}
        result = service.generate_reading_report("2021001", data)
        assert result["title"] == "2021001 的阅读报告"

    def test_summary_structure(self):
        """summary 包含正确字段"""
        service = ReportService()
        data = {"total_borrows": 40, "reading_score": 70.0}
        result = service.generate_reading_report("2021001", data)
        summary = result["summary"]
        assert "total_borrows" in summary
        assert "reading_score" in summary
        assert "favorite_category" in summary
        assert "reading_level" in summary

    def test_empty_analysis_data(self):
        """空分析数据也能生成报告"""
        service = ReportService()
        data = {}
        result = service.generate_reading_report("2021001", data)
        assert result["title"] is not None


class TestGenerateGroupReport:
    def test_generate_group_report_returns_dict(self):
        """返回字典结构"""
        service = ReportService()
        group_data = {
            "total_members": 500,
            "total_borrows": 2000,
            "category_distribution": {},
            "top_books": [],
            "trends": {}
        }
        result = service.generate_group_report("计算机学院", group_data)
        assert isinstance(result, dict)

    def test_group_report_has_required_fields(self):
        """群体报告包含必要字段"""
        service = ReportService()
        group_data = {
            "total_members": 100,
            "total_borrows": 500,
            "category_distribution": {"工业技术": 200},
            "top_books": [{"id": "BK1", "title": "Python"}],
            "trends": {}
        }
        result = service.generate_group_report("计算机学院", group_data)
        assert "title" in result
        assert "total_members" in result
        assert "total_borrows" in result
        assert "category_distribution" in result

    def test_group_report_college_name(self):
        """报告标题包含学院名"""
        service = ReportService()
        group_data = {"total_members": 100, "total_borrows": 500}
        result = service.generate_group_report("文学院", group_data)
        assert "文学院" in result["title"]


class TestCalculateReadingLevel:
    def test_excellent_level(self):
        """优秀 (>=80分)"""
        service = ReportService()
        assert service._calculate_reading_level(85.0) == "优秀"
        assert service._calculate_reading_level(90.0) == "优秀"
        assert service._calculate_reading_level(80.0) == "优秀"

    def test_good_level(self):
        """良好 (60-79分)"""
        service = ReportService()
        assert service._calculate_reading_level(70.0) == "良好"
        assert service._calculate_reading_level(60.0) == "良好"
        assert service._calculate_reading_level(79.0) == "良好"

    def test_medium_level(self):
        """中等 (40-59分)"""
        service = ReportService()
        assert service._calculate_reading_level(50.0) == "中等"
        assert service._calculate_reading_level(40.0) == "中等"
        assert service._calculate_reading_level(49.0) == "中等"

    def test_low_level(self):
        """待提高 (<40分)"""
        service = ReportService()
        assert service._calculate_reading_level(30.0) == "待提高"
        assert service._calculate_reading_level(0.0) == "待提高"
        assert service._calculate_reading_level(39.0) == "待提高"
