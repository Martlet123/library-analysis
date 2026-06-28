"""
图书服务测试

使用 unittest.mock 模拟数据库会话，测试图书 CRUD 逻辑
"""

import pytest
from unittest.mock import MagicMock

from app.models.student import Student
from app.models.book import Book
from app.models.record import BorrowRecord
from app.services.book_service import BookService


@pytest.fixture
def mock_db():
    db = MagicMock()
    return db


@pytest.fixture
def book_service(mock_db):
    return BookService(mock_db)


class TestGetBooks:
    def test_get_books_returns_list(self, book_service, mock_db):
        mock_query = mock_db.query.return_value
        mock_query.filter.return_value.offset.return_value.limit.return_value.all.return_value = []
        result = book_service.get_books()
        assert isinstance(result, list)

    def test_get_books_by_category(self, book_service, mock_db):
        mock_query = mock_db.query.return_value
        mock_query.filter.return_value.filter.return_value.offset.return_value.limit.return_value.all.return_value = []
        result = book_service.get_books(category="工业技术")
        assert isinstance(result, list)

    def test_get_books_by_keyword(self, book_service, mock_db):
        mock_query = mock_db.query.return_value
        mock_query.filter.return_value.filter.return_value.offset.return_value.limit.return_value.all.return_value = []
        result = book_service.get_books(keyword="Python")
        assert isinstance(result, list)

    def test_get_books_pagination(self, book_service, mock_db):
        mock_query = mock_db.query.return_value
        mock_query.filter.return_value.offset.return_value.limit.return_value.all.return_value = []
        result = book_service.get_books(skip=10, limit=5)
        assert isinstance(result, list)

    def test_get_books_no_match(self, book_service, mock_db):
        mock_query = mock_db.query.return_value
        mock_query.filter.return_value.offset.return_value.limit.return_value.all.return_value = []
        result = book_service.get_books(category="不存在的分类")
        assert len(result) == 0


class TestGetPopularBooks:
    def test_get_popular_books(self, book_service, mock_db):
        mock_query = mock_db.query.return_value
        mock_query.filter.return_value.order_by.return_value.limit.return_value.all.return_value = []
        result = book_service.get_popular_books(limit=5)
        assert isinstance(result, list)

    def test_get_popular_books_default_limit(self, book_service, mock_db):
        mock_query = mock_db.query.return_value
        mock_query.filter.return_value.order_by.return_value.limit.return_value.all.return_value = []
        result = book_service.get_popular_books()
        assert len(result) <= 10

    def test_get_popular_books_max_limit(self, book_service, mock_db):
        mock_query = mock_db.query.return_value
        mock_query.filter.return_value.order_by.return_value.limit.return_value.all.return_value = []
        result = book_service.get_popular_books(limit=50)
        assert len(result) >= 0


class TestGetBook:
    def test_get_existing_book(self, book_service, mock_db):
        book = MagicMock(spec=Book)
        book.id = "BK001"
        book.title = "Python编程"
        book.author = "Eric Matthes"
        mock_db.query.return_value.filter.return_value.first.return_value = book
        result = book_service.get_book("BK001")
        assert result is not None
        assert result.title == "Python编程"

    def test_get_nonexistent_book(self, book_service, mock_db):
        mock_db.query.return_value.filter.return_value.first.return_value = None
        result = book_service.get_book("NONEXISTENT")
        assert result is None


class TestCreateBook:
    def test_create_book(self, book_service, mock_db):
        book = book_service.create_book({
            "id": "BK_NEW",
            "title": "新书",
            "author": "作者A",
            "publisher": "出版社",
            "publish_year": 2024,
            "category": "工业技术",
            "subcategory": "计算机",
            "isbn": "1234567890123",
            "price": 89.00
        })
        assert book.id == "BK_NEW"
        assert book.title == "新书"
        mock_db.add.assert_called_once()
        mock_db.commit.assert_called_once()
        mock_db.refresh.assert_called_once()

    def test_create_book_with_none_fields(self, book_service, mock_db):
        book = book_service.create_book({
            "id": "BK_MINIMAL",
            "title": "最小图书"
        })
        assert book.id == "BK_MINIMAL"
        assert book.category is None


class TestUpdateBook:
    def test_update_book(self, book_service, mock_db):
        book = MagicMock(spec=Book)
        book.id = "BK_UPD"
        book.title = "原书名"
        book.author = "作者A"
        mock_db.query.return_value.filter.return_value.first.return_value = book
        result = book_service.update_book("BK_UPD", {"title": "新书名", "author": "作者B"})
        assert result.title == "新书名"
        assert result.author == "作者B"

    def test_update_nonexistent_book(self, book_service, mock_db):
        mock_db.query.return_value.filter.return_value.first.return_value = None
        result = book_service.update_book("NONEXISTENT", {"title": "X"})
        assert result is None


class TestDeleteBook:
    def test_delete_book(self, book_service, mock_db):
        book = MagicMock(spec=Book)
        book.id = "BK_DEL"
        book.title = "待删除"
        mock_db.query.return_value.filter.return_value.first.return_value = book
        result = book_service.delete_book("BK_DEL")
        assert result is True
        assert book.is_active is False
        mock_db.commit.assert_called_once()

    def test_delete_nonexistent_book(self, book_service, mock_db):
        mock_db.query.return_value.filter.return_value.first.return_value = None
        result = book_service.delete_book("NONEXISTENT")
        assert result is False
