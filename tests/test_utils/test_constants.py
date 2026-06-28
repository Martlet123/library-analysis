"""
常量测试

测试 constants.py 中的各项常量定义是否正确
"""

from app.utils.constants import (
    BORROW_STATUS,
    BOOK_CATEGORIES,
    GENDER_OPTIONS,
    DEFAULT_PAGE_SIZE,
    MAX_PAGE_SIZE,
)


class TestBorrowStatus:
    """BORROW_STATUS 测试"""

    def test_has_active_status(self):
        assert BORROW_STATUS["ACTIVE"] == "active"

    def test_has_returned_status(self):
        assert BORROW_STATUS["RETURNED"] == "returned"

    def test_has_overdue_status(self):
        assert BORROW_STATUS["OVERDUE"] == "overdue"

    def test_has_lost_status(self):
        assert BORROW_STATUS["LOST"] == "lost"

    def test_has_exactly_four_statuses(self):
        assert len(BORROW_STATUS) == 4


class TestBookCategories:
    """BOOK_CATEGORIES 测试"""

    def test_is_list(self):
        assert isinstance(BOOK_CATEGORIES, list)

    def test_has_standard_categories(self):
        """应包含标准中图分类"""
        assert "工业技术" in BOOK_CATEGORIES
        assert "文学、艺术" in BOOK_CATEGORIES
        assert "自然科学总论" in BOOK_CATEGORIES

    def test_has_non_empty_strings(self):
        """所有分类应为非空字符串"""
        for cat in BOOK_CATEGORIES:
            assert isinstance(cat, str)
            assert len(cat) > 0

    def test_has_at_least_ten_categories(self):
        assert len(BOOK_CATEGORIES) >= 10


class TestGenderOptions:
    """GENDER_OPTIONS 测试"""

    def test_has_two_options(self):
        assert len(GENDER_OPTIONS) == 2

    def test_has_male(self):
        assert "男" in GENDER_OPTIONS

    def test_has_female(self):
        assert "女" in GENDER_OPTIONS


class TestPaginationDefaults:
    """分页默认值测试"""

    def test_default_page_size(self):
        assert DEFAULT_PAGE_SIZE == 20

    def test_max_page_size(self):
        assert MAX_PAGE_SIZE == 100

    def test_max_is_greater_than_default(self):
        assert MAX_PAGE_SIZE > DEFAULT_PAGE_SIZE
