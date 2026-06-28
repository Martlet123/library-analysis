"""
分析 API 测试

使用 TestClient 和 Docker PostgreSQL 测试分析接口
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
    Student
    Book
    BorrowRecord
    User
    return True


class TestAnalysisAPI:
    def test_get_student_analysis(self, client, init_db):
        student_data = {
            "id": "2023001",
            "name": "分析测试",
            "gender": "男",
            "college": "计算机学院",
            "major": "计算机科学与技术",
            "class_": "1班",
            "enrollment_year": 2023
        }
        client.post("/api/students", json=student_data)

        response = client.get("/api/analysis/student/2023001")
        assert response.status_code == 200
        data = response.json()
        assert "student_id" in data
        assert data["student_id"] == "2023001"
        assert "category_preferences" in data
        assert "trend_data" in data
        assert "reading_score" in data

    def test_get_group_analysis(self, client, init_db):
        response = client.get("/api/analysis/group")
        assert response.status_code == 200
        data = response.json()
        assert "items" in data
        assert "total" in data

    def test_get_recommendations(self, client, init_db):
        response = client.get("/api/analysis/recommend/2023001")
        assert response.status_code == 200
        data = response.json()
        assert "student_id" in data
        assert "recommendations" in data

    def test_get_reports_student(self, client, init_db):
        response = client.get("/api/reports/student/2023001")
        assert response.status_code == 200
        data = response.json()
        assert "title" in data
        assert "summary" in data
