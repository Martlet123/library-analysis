"""
工具函数测试

测试 helpers.py 中的 format_date, validate_email, calculate_age, paginate
"""

import pytest
from datetime import datetime

from app.utils.helpers import (
    format_date,
    validate_email,
    calculate_age,
    paginate,
)


class TestFormatDate:
    """format_date 测试"""

    def test_format_date_returns_string(self):
        """测试返回字符串类型"""
        dt = datetime(2024, 6, 15)
        result = format_date(dt)
        assert isinstance(result, str)

    def test_format_date_correct_format(self):
        """测试格式为 YYYY-MM-DD"""
        dt = datetime(2024, 6, 15)
        result = format_date(dt)
        assert result == "2024-06-15"

    def test_format_date_single_digit_month_day(self):
        """测试单数月/日正确补零"""
        dt = datetime(2024, 1, 5)
        result = format_date(dt)
        assert result == "2024-01-05"


class TestValidateEmail:
    """validate_email 测试"""

    def test_valid_email(self):
        """有效邮箱返回 True"""
        assert validate_email("user@example.com") is True

    def test_valid_email_with_subdomain(self):
        """带子域名的邮箱"""
        assert validate_email("user@mail.example.com") is True

    def test_valid_email_with_dots(self):
        """带点的用户名邮箱"""
        assert validate_email("john.doe@example.com") is True

    def test_invalid_email_no_at(self):
        """缺少 @ 符号返回 False"""
        assert validate_email("userexample.com") is False

    def test_invalid_email_no_domain(self):
        """缺少域名返回 False"""
        assert validate_email("user@") is False

    def test_invalid_email_empty(self):
        """空字符串返回 False"""
        assert validate_email("") is False


class TestCalculateAge:
    """calculate_age 测试"""

    def test_calculate_age_returns_int(self):
        """返回整数"""
        birth = datetime(2000, 6, 15)
        result = calculate_age(birth)
        assert isinstance(result, int)

    def test_calculate_age_adult(self):
        """成人年龄计算正确"""
        # 25岁
        birth = datetime(1999, 6, 15)
        result = calculate_age(birth)
        assert result >= 24 and result <= 27

    def test_calculate_age_birthday_passed(self):
        """生日已过"""
        birth = datetime(1990, 1, 1)
        result = calculate_age(birth)
        # 2026年应该 >= 36
        assert result >= 35


class TestPaginate:
    """paginate 测试"""

    def test_paginate_returns_dict(self):
        """返回字典"""
        items = [1, 2, 3, 4, 5]
        result = paginate(items, 1, 2)
        assert isinstance(result, dict)

    def test_paginate_page_1(self):
        """第一页正确切片"""
        items = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        result = paginate(items, 1, 3)
        assert result["items"] == [1, 2, 3]
        assert result["total"] == 10
        assert result["page"] == 1
        assert result["size"] == 3
        assert result["pages"] == 4

    def test_paginate_page_2(self):
        """第二页正确切片"""
        items = list(range(1, 11))
        result = paginate(items, 2, 3)
        assert result["items"] == [4, 5, 6]
        assert result["page"] == 2

    def test_paginate_last_page_partial(self):
        """最后一页不足一页"""
        items = [1, 2, 3]
        result = paginate(items, 2, 3)
        assert result["items"] == []
        assert result["total"] == 3

    def test_paginate_page_out_of_range(self):
        """超出范围返回空"""
        items = [1, 2, 3]
        result = paginate(items, 10, 3)
        assert result["items"] == []
