"""
学生服务测试

使用 unittest.mock 模拟数据库会话，测试学生 CRUD 逻辑
"""

import pytest
from unittest.mock import MagicMock

from app.models.student import Student
from app.services.student_service import StudentService


@pytest.fixture
def mock_db():
    """创建模拟数据库会话"""
    db = MagicMock()
    return db


@pytest.fixture
def student_service(mock_db):
    return StudentService(mock_db)


@pytest.fixture
def sample_student():
    student = MagicMock(spec=Student)
    student.id = "2021001"
    student.name = "张三"
    student.gender = "男"
    student.college = "计算机学院"
    student.major = "计算机科学与技术"
    student.class_ = "1班"
    student.enrollment_year = 2021
    student.borrow_records = []
    return student


class TestGetStudents:
    def test_get_students_returns_list(self, student_service, mock_db, sample_student):
        chain = mock_db.query.return_value.filter.return_value
        chain.offset.return_value.limit.return_value.all.return_value = [sample_student]
        result = student_service.get_students()
        assert isinstance(result, list)
        assert len(result) == 1

    def test_get_students_by_college(self, student_service, mock_db, sample_student):
        chain = mock_db.query.return_value.filter.return_value
        chain.filter.return_value.offset.return_value.limit.return_value.all.return_value = [sample_student]
        result = student_service.get_students(college="计算机学院")
        assert len(result) == 1
        assert result[0].college == "计算机学院"

    def test_get_students_by_college_not_found(self, student_service, mock_db):
        chain = mock_db.query.return_value.filter.return_value
        chain.filter.return_value.offset.return_value.limit.return_value.all.return_value = []
        result = student_service.get_students(college="文学院")
        assert len(result) == 0

    def test_get_students_by_major(self, student_service, mock_db, sample_student):
        chain = mock_db.query.return_value.filter.return_value
        chain.filter.return_value.offset.return_value.limit.return_value.all.return_value = [sample_student]
        result = student_service.get_students(major="计算机科学与技术")
        assert len(result) == 1

    def test_get_students_pagination(self, student_service, mock_db):
        chain = mock_db.query.return_value.filter.return_value
        chain.offset.return_value.limit.return_value.all.return_value = []
        result = student_service.get_students(skip=10, limit=5)
        assert len(result) == 0

    def test_get_students_mixed_filter(self, student_service, mock_db, sample_student):
        q1 = mock_db.query.return_value.filter.return_value
        q2 = q1.filter.return_value
        q3 = q2.filter.return_value
        q3.offset.return_value.limit.return_value.all.return_value = [sample_student]
        result = student_service.get_students(college="计算机学院", major="计算机科学与技术")
        assert len(result) == 1
        assert result[0].name == "张三"


class TestGetStudent:
    def test_get_existing_student(self, student_service, mock_db, sample_student):
        mock_db.query.return_value.filter.return_value.first.return_value = sample_student
        result = student_service.get_student("2021001")
        assert result is not None
        assert result.name == "张三"

    def test_get_nonexistent_student(self, student_service, mock_db):
        mock_db.query.return_value.filter.return_value.first.return_value = None
        result = student_service.get_student("NONEXISTENT")
        assert result is None


class TestCreateStudent:
    def test_create_student(self, student_service, mock_db):
        data = {
            "id": "2021002",
            "name": "李四",
            "gender": "女",
            "college": "文学院",
            "major": "汉语言文学",
            "class_": "1班",
            "enrollment_year": 2021
        }
        result = student_service.create_student(data)
        assert result.id == "2021002"
        assert result.name == "李四"
        mock_db.add.assert_called_once()
        mock_db.commit.assert_called_once()
        mock_db.refresh.assert_called_once()

    def test_create_student_defaults(self, student_service, mock_db):
        result = student_service.create_student({"id": "2021003", "name": "王五"})
        assert result.name == "王五"
        assert result.college is None


class TestUpdateStudent:
    def test_update_student_name(self, student_service, mock_db, sample_student):
        mock_db.query.return_value.filter.return_value.first.return_value = sample_student
        result = student_service.update_student("2021001", {"name": "张三(改名)"})
        assert result is not None
        assert result.name == "张三(改名)"

    def test_update_student_college(self, student_service, mock_db, sample_student):
        mock_db.query.return_value.filter.return_value.first.return_value = sample_student
        result = student_service.update_student("2021001", {"college": "计算机科学与工程学院"})
        assert result.college == "计算机科学与工程学院"

    def test_update_nonexistent_student(self, student_service, mock_db):
        mock_db.query.return_value.filter.return_value.first.return_value = None
        result = student_service.update_student("NONEXISTENT", {"name": "X"})
        assert result is None


class TestDeleteStudent:
    def test_delete_student(self, student_service, mock_db, sample_student):
        mock_db.query.return_value.filter.return_value.first.return_value = sample_student
        result = student_service.delete_student("2021001")
        assert result is True
        assert sample_student.is_active is False
        mock_db.commit.assert_called_once()

    def test_delete_nonexistent_student(self, student_service, mock_db):
        mock_db.query.return_value.filter.return_value.first.return_value = None
        result = student_service.delete_student("NONEXISTENT")
        assert result is False
