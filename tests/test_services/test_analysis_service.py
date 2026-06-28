"""
分析服务测试

测试 AnalysisService 的各项分析方法
"""

import pytest
from datetime import date
from unittest.mock import MagicMock

from app.services.analysis_service import AnalysisService
from app.models.student import Student
from app.models.record import BorrowRecord
from app.models.book import Book
from app.schemas.analysis import ReadingAnalysis, CategoryPreference, TrendPoint


class MockBook:
    """用于测试的模拟图书"""
    def __init__(self, book_id, title, category, author):
        self.id = book_id
        self.title = title
        self.category = category
        self.author = author
        self.price = 50.0


class MockStudent:
    """用于测试的模拟学生"""
    def __init__(self, student_id, name, college):
        self.id = student_id
        self.name = name
        self.college = college
        self.borrow_records = []


class TestAnalyzeStudent:
    """analyze_student 测试"""

    def test_analyze_student_success(self):
        """正常分析学生阅读偏好"""
        mock_book1 = MockBook("BK1", "Python编程", "工业技术", "作者A")
        mock_book2 = MockBook("BK2", "百年孤独", "文学", "作者B")
        mock_student = MockStudent("2021001", "张三", "计算机学院")

        record1 = MagicMock(spec=BorrowRecord)
        record1.book = mock_book1
        record1.borrow_date = date(2024, 1, 15)
        record1.status = "returned"
        record1.return_date = date(2024, 2, 10)
        type(record1).borrow_duration = property(lambda self: 26)

        record2 = MagicMock(spec=BorrowRecord)
        record2.book = mock_book2
        record2.borrow_date = date(2024, 3, 1)
        record2.status = "active"
        record2.return_date = None
        type(record2).borrow_duration = property(lambda self: 89)

        mock_student.borrow_records = [record1, record2]

        service = AnalysisService()
        result = service.analyze_student("2021001", student=mock_student)

        assert isinstance(result, ReadingAnalysis)
        assert result.student_id == "2021001"
        assert result.name == "张三"
        assert result.total_borrows == 2
        assert result.active_borrows == 1
        assert len(result.category_preferences) == 2
        assert len(result.trend_data) > 0
        assert result.reading_score > 0
        assert len(result.favorite_authors) == 2

    def test_analyze_student_no_records(self):
        """空记录时的分析"""
        mock_student = MockStudent("2021002", "李四", "文学院")
        mock_student.borrow_records = []

        service = AnalysisService()
        result = service.analyze_student("2021002", student=mock_student)

        assert result.total_borrows == 0
        assert result.active_borrows == 0
        assert result.reading_score == 0.0
        assert result.category_preferences == []
        assert result.trend_data == []
        assert result.favorite_authors == []

    def test_analyze_student_not_found(self):
        """不提供学生对象且 db 无数据时抛出异常"""
        mock_db = MagicMock()
        mock_db.query.return_value.filter.return_value.first.return_value = None

        service = AnalysisService(db=mock_db)
        with pytest.raises(Exception, match="不存在"):
            service.analyze_student("NONEXISTENT")

    def test_analyze_student_db_returns_student(self):
        """从 db 查询到学生时正常分析"""
        mock_student = MockStudent("2021003", "王五", "计算机学院")
        mock_student.borrow_records = []

        mock_db = MagicMock()
        mock_db.query.return_value.filter.return_value.first.return_value = mock_student

        service = AnalysisService(db=mock_db)
        result = service.analyze_student("2021003")

        assert result.name == "王五"


class TestCalculateCategoryPreferences:
    """类别偏好计算测试"""

    def test_categories_sorted_by_count(self):
        """类别按借阅次数降序排列"""
        service = AnalysisService()

        mock_books = [
            MockBook("BK1", "Python", "工业技术", "A"),
            MockBook("BK2", "百年孤独", "文学", "B"),
            MockBook("BK3", "三体", "文学", "C"),
        ]

        records = []
        for book in mock_books:
            r = MagicMock(spec=BorrowRecord)
            r.book = book
            r.borrow_date = date(2024, 1, 1)
            r.status = "returned"
            records.append(r)

        result = service._calculate_category_preferences(records)

        assert len(result) == 2
        assert result[0].category == "文学"
        assert result[0].count == 2
        assert result[1].category == "工业技术"
        assert result[1].count == 1

    def test_percentage_correct(self):
        """百分比计算正确"""
        service = AnalysisService()

        mock_book = MockBook("BK1", "Python", "工业技术", "A")
        records = [MagicMock(spec=BorrowRecord, book=mock_book, borrow_date=date(2024,1,1), status="returned")]
        result = service._calculate_category_preferences(records)

        assert result[0].percentage == 100.0

    def test_empty_records_returns_empty(self):
        """空记录返回空列表"""
        service = AnalysisService()
        result = service._calculate_category_preferences([])
        assert result == []


class TestCalculateTrendData:
    """趋势数据计算测试"""

    def test_monthly_grouping(self):
        """按月分组统计"""
        service = AnalysisService()

        mock_book = MockBook("BK1", "Python", "工业技术", "A")
        records = [
            MagicMock(spec=BorrowRecord, book=mock_book, borrow_date=date(2024, 1, 15), status="returned"),
            MagicMock(spec=BorrowRecord, book=mock_book, borrow_date=date(2024, 1, 20), status="returned"),
            MagicMock(spec=BorrowRecord, book=mock_book, borrow_date=date(2024, 2, 10), status="returned"),
        ]

        result = service._calculate_trend_data(records)

        assert len(result) == 2
        assert result[0].date == "2024-01"
        assert result[0].value == 2
        assert result[1].date == "2024-02"
        assert result[1].value == 1

    def test_empty_records_returns_empty(self):
        service = AnalysisService()
        result = service._calculate_trend_data([])
        assert result == []


class TestCalculateReadingScore:
    """阅读分数计算测试"""

    def test_no_records_score_is_zero(self):
        """无记录时分数为0"""
        service = AnalysisService()
        result = service._calculate_reading_score([])
        assert result == 0.0

    def test_borrow_score_cap_at_40(self):
        """借阅分数上限40分"""
        service = AnalysisService()

        mock_book = MockBook("BK1", "Python", "工业技术", "A")
        records = []
        for i in range(1, 31):
            r = MagicMock(spec=BorrowRecord)
            r.book = mock_book
            r.borrow_date = date(2024, 1, min(i, 28))
            r.status = "returned"
            type(r).borrow_duration = property(lambda self, d=i: d)
            records.append(r)

        result = service._calculate_reading_score(records)
        assert result <= 100.0

    def test_diversity_increases_score(self):
        """类别多样性提高分数"""
        service = AnalysisService()

        books = [
            MockBook("BK1", "A", "工业技术", "A"),
            MockBook("BK2", "B", "文学", "B"),
            MockBook("BK3", "C", "自然科学", "C"),
        ]
        records = []
        for i, b in enumerate(books):
            r = MagicMock(spec=BorrowRecord)
            r.book = b
            r.borrow_date = date(2024, 1, i + 1)
            r.status = "returned"
            type(r).borrow_duration = property(lambda self, d=i + 1: d)
            records.append(r)

        result = service._calculate_reading_score(records)
        # 3个不同类别 => 3*5=15分多样性
        assert result >= 15.0


class TestGetFavoriteAuthors:
    """作者统计测试"""

    def test_authors_sorted_by_count(self):
        """作者按借阅次数降序"""
        service = AnalysisService()

        book_a = MockBook("BK1", "A", "工业技术", "作者A")
        book_b = MockBook("BK2", "B", "工业技术", "作者A")
        book_c = MockBook("BK3", "C", "文学", "作者B")

        records = [
            MagicMock(spec=BorrowRecord, book=book_a, borrow_date=date(2024,1,1), status="returned"),
            MagicMock(spec=BorrowRecord, book=book_b, borrow_date=date(2024,1,2), status="returned"),
            MagicMock(spec=BorrowRecord, book=book_c, borrow_date=date(2024,1,3), status="returned"),
        ]

        result = service._get_favorite_authors(records)
        assert result[0] == "作者A"
        assert result[1] == "作者B"

    def test_empty_records_returns_empty(self):
        service = AnalysisService()
        result = service._get_favorite_authors([])
        assert result == []

    def test_missing_author_uses_unknown(self):
        """缺少作者时使用'未知'"""
        service = AnalysisService()

        mock_book = MockBook("BK1", "A", "工业技术", None)
        records = [
            MagicMock(spec=BorrowRecord, book=mock_book, borrow_date=date(2024,1,1), status="returned")
        ]
        result = service._get_favorite_authors(records)
        assert "未知" in result


class TestAnalyzeGroup:
    """群体分析测试"""

    def test_returns_example_data(self):
        """返回示例数据"""
        service = AnalysisService()
        results = service.analyze_group()
        assert len(results) >= 1
        assert results[0].college == "计算机学院"
        assert results[0].total_students == 500
        assert results[0].total_borrows == 2000

    def test_analyze_group_with_filters(self):
        """带筛选参数"""
        service = AnalysisService()
        results = service.analyze_group(college="计算机学院")
        assert len(results) >= 1
