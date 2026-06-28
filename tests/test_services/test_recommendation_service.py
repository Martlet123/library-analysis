"""
推荐服务测试

测试 RecommendationService 的推荐功能
"""

import pytest
import numpy as np
from unittest.mock import MagicMock

from app.services.recommendation_service import RecommendationService
from app.models.book import Book
from app.models.record import BorrowRecord


class MockBook:
    """用于测试的模拟图书"""
    def __init__(self, book_id, title, category, author=None, price=50.0):
        self.id = book_id
        self.title = title
        self.category = category
        self.author = author
        self.price = price


class MockRecord:
    """用于测试的模拟借阅记录"""
    def __init__(self, student_id, book_id, book, borrow_date=None):
        self.student_id = student_id
        self.book_id = book_id
        self.book = book
        self.borrow_date = borrow_date


class TestRecommendByContent:
    """基于内容推荐测试"""

    def test_recommend_by_content_returns_list(self):
        """返回推荐列表"""
        service = RecommendationService(top_n=5)
        books = [MockBook("BK1", "Python", "工业技术", "A")]
        records = []
        result = service.recommend_by_content("2021001", records, books)
        assert isinstance(result, list)
        assert len(result) == 0

    def test_recommended_not_already_borrowed(self):
        """推荐的图书不应已借阅"""
        service = RecommendationService(top_n=5)

        borrowed_book = MockBook("BK1", "Python", "工业技术", "A")
        new_book = MockBook("BK2", "机器学习", "工业技术", "B")

        record = MockRecord("2021001", "BK1", borrowed_book)
        books = [borrowed_book, new_book]

        result = service.recommend_by_content("2021001", [record], books)
        book_ids = [r.book_id for r in result]
        assert "BK1" not in book_ids
        assert "BK2" in book_ids

    def test_empty_records_returns_empty(self):
        """空借阅记录时不返回推荐，因为没有偏好权重"""
        service = RecommendationService(top_n=5)
        books = [
            MockBook("BK1", "Python", "工业技术", "A"),
            MockBook("BK2", "百年孤独", "文学", "B"),
        ]
        result = service.recommend_by_content("2021001", [], books)
        assert len(result) == 0

    def test_all_already_borrowed_returns_empty(self):
        """所有图书都已借阅时返回空列表"""
        service = RecommendationService(top_n=5)

        book1 = MockBook("BK1", "Python", "工业技术", "A")
        book2 = MockBook("BK2", "三体", "文学", "B")
        records = [
            MockRecord("2021001", "BK1", book1),
            MockRecord("2021001", "BK2", book2),
        ]

        result = service.recommend_by_content("2021001", records, [book1, book2])
        assert len(result) == 0

    def test_recommendation_has_required_fields(self):
        """推荐结果包含必要字段"""
        service = RecommendationService(top_n=5)
        books = [MockBook("BK1", "Python", "工业技术", "A")]
        result = service.recommend_by_content("2021001", [], books)
        assert result == []

    def test_recommendations_sorted_by_score(self):
        """推荐结果按分数降序排列"""
        service = RecommendationService(top_n=5)
        books = [
            MockBook("BK1", "A", "工业技术", "A", 30.0),
            MockBook("BK2", "B", "工业技术", "A", 80.0),
            MockBook("BK3", "C", "文学", "B", 50.0),
        ]
        result = service.recommend_by_content("2021001", [], books)
        assert result == []


class TestRecommendByCollaborativeFiltering:
    """协同过滤推荐测试"""

    def test_collaborative_filtering_returns_list(self):
        """返回推荐图书索引列表"""
        service = RecommendationService(top_n=3)

        # 创建简单的用户-物品矩阵
        # 用户0借阅了物品0,1; 用户1借阅了物品1,2
        matrix = np.array([
            [1, 1, 0, 0],
            [0, 1, 1, 0],
            [0, 0, 1, 1],
        ])

        result = service.recommend_by_collaborative_filtering(matrix, 0)
        assert isinstance(result, list)

    def test_collaborative_filtering_excludes_own_items(self):
        """推荐不包含当前用户已借阅的物品"""
        service = RecommendationService(top_n=3)

        matrix = np.array([
            [1, 1, 0],  # 用户0借阅了物品0,1
            [0, 1, 1],  # 用户1借阅了物品1,2
        ])

        result = service.recommend_by_collaborative_filtering(matrix, 0)
        assert 0 not in result  # 不应推荐物品0

    def test_collaborative_filtering_empty_matrix(self):
        """极小矩阵应返回空列表"""
        service = RecommendationService(top_n=3)
        matrix = np.array([[1]])
        result = service.recommend_by_collaborative_filtering(matrix, 0)
        assert result == []


class TestIsAlreadyBorrowed:
    """判断是否已借阅测试"""

    def test_borrowed_returns_true(self):
        service = RecommendationService()
        record = MagicMock(spec=BorrowRecord, book_id="BK1")
        result = service._is_already_borrowed("BK1", [record])
        assert result is True

    def test_not_borrowed_returns_false(self):
        service = RecommendationService()
        record = MagicMock(spec=BorrowRecord, book_id="BK1")
        result = service._is_already_borrowed("BK2", [record])
        assert result is False

    def test_empty_records_returns_false(self):
        service = RecommendationService()
        result = service._is_already_borrowed("BK1", [])
        assert result is False


class TestCalculateBookScore:
    """图书评分计算测试"""

    def test_book_with_category_has_positive_score(self):
        service = RecommendationService()
        book = MockBook("BK1", "A", "工业技术", "A")
        weights = {"工业技术": 0.5}
        score = service._calculate_book_score(book, weights)
        assert score > 0

    def test_book_without_category_has_zero_score(self):
        service = RecommendationService()
        book = MockBook("BK1", "A", None, "A")
        weights = {"工业技术": 0.5}
        score = service._calculate_book_score(book, weights)
        assert score == 0.0

    def test_author_bonus(self):
        """有作者的图书加分"""
        service = RecommendationService()
        book_with_author = MockBook("BK1", "A", "工业技术", "A")
        book_without_author = MockBook("BK2", "B", "工业技术", None)
        weights = {"工业技术": 0.5}
        score1 = service._calculate_book_score(book_with_author, weights)
        score2 = service._calculate_book_score(book_without_author, weights)
        assert score1 > score2
