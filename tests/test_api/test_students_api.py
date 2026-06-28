"""
学生 API 测试

使用 TestClient 和 Docker PostgreSQL 测试学生管理接口
"""

import os
import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.models.student import Student
from app.models.book import Book
from app.models.record import BorrowRecord
from app.models.user import User
from app.database import Base, get_db, engine
from app.core.security import hash_password

os.environ["TESTING"] = "1"
os.environ["APP_ENV"] = "testing"


@pytest.fixture(scope="session", autouse=True)
def setup_test_database():
    """创建测试数据库表"""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def db_session():
    """获取数据库会话，每个测试后回滚"""
    from sqlalchemy.orm import sessionmaker
    Session = sessionmaker(bind=engine)
    session = Session()
    yield session
    session.rollback()
    session.close()


@pytest.fixture
def client(db_session):
    """创建带数据库依赖的测试客户端"""
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()


@pytest.fixture
def init_db():
    """确保模型被导入以触发映射器配置"""
    Student
    Book
    BorrowRecord
    User
    return True


class TestHealthCheck:
    def test_health_check(self, client):
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"

    def test_root(self, client):
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "version" in data


class TestStudentAPI:
    def test_get_students_returns_list(self, client, init_db):
        response = client.get("/api/students")
        assert response.status_code == 200
        data = response.json()
        assert "items" in data
        assert "total" in data
        assert "page" in data

    def test_get_students_with_filters(self, client, init_db):
        response = client.get("/api/students?college=计算机学院")
        assert response.status_code == 200
        data = response.json()
        assert data["page"] == 1

    def test_get_students_pagination(self, client, init_db):
        response = client.get("/api/students?page=1&size=10")
        assert response.status_code == 200
        data = response.json()
        assert data["size"] == 10

    def test_create_student(self, client, init_db):
        student_data = {
            "id": "2021011",
            "name": "测试学生",
            "gender": "男",
            "college": "计算机学院",
            "major": "计算机科学与技术",
            "class_": "1班",
            "enrollment_year": 2021
        }
        response = client.post("/api/students", json=student_data)
        assert response.status_code == 201
        data = response.json()
        assert data["id"] == "2021011"
        assert data["name"] == "测试学生"

    def test_get_student_detail(self, client, init_db):
        # 先创建学生
        student_data = {
            "id": "2021012",
            "name": "详情测试",
            "gender": "女",
            "college": "文学院",
            "major": "汉语言文学",
            "class_": "2班",
            "enrollment_year": 2021
        }
        client.post("/api/students", json=student_data)

        # 获取详情
        response = client.get("/api/students/2021012")
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "详情测试"

    def test_get_nonexistent_student(self, client, init_db):
        response = client.get("/api/students/NONEXISTENT")
        assert response.status_code == 404

    def test_update_student(self, client, init_db):
        # 先创建学生
        student_data = {
            "id": "2021013",
            "name": "原姓名",
            "college": "计算机学院"
        }
        client.post("/api/students", json=student_data)

        # 更新
        response = client.put("/api/students/2021013", json={"name": "新姓名"})
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "新姓名"

    def test_delete_student(self, client, init_db):
        # 先创建学生
        student_data = {
            "id": "2021014",
            "name": "待删除",
            "college": "计算机学院"
        }
        client.post("/api/students", json=student_data)

        # 删除
        response = client.delete("/api/students/2021014")
        assert response.status_code == 200

        # 验证已删除
        response = client.get("/api/students/2021014")
        assert response.status_code == 404
