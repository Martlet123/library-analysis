"""
图书 API 测试

使用 TestClient 和 Docker PostgreSQL 测试图书管理接口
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


class TestBooksAPI:
    def test_get_books_returns_list(self, client, init_db):
        response = client.get("/api/books")
        assert response.status_code == 200
        data = response.json()
        assert "items" in data
        assert "total" in data

    def test_get_books_with_keyword(self, client, init_db):
        response = client.get("/api/books?keyword=Python")
        assert response.status_code == 200

    def test_get_popular_books(self, client, init_db):
        response = client.get("/api/books/popular?limit=5")
        assert response.status_code == 200
        data = response.json()
        assert "items" in data

    def test_create_book(self, client, init_db):
        book_data = {
            "id": "BK_API_1",
            "title": "API测试图书",
            "author": "测试作者",
            "publisher": "测试出版社",
            "publish_year": 2024,
            "category": "工业技术",
            "subcategory": "计算机",
            "isbn": "9780000000001",
            "price": 69.00
        }
        response = client.post("/api/books", json=book_data)
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "API测试图书"

    def test_update_book(self, client, init_db):
        book_data = {
            "id": "BK_API_2",
            "title": "原书名",
            "author": "作者A"
        }
        client.post("/api/books", json=book_data)

        response = client.put("/api/books/BK_API_2", json={"title": "新书名"})
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "新书名"

    def test_delete_book(self, client, init_db):
        book_data = {
            "id": "BK_API_3",
            "title": "待删除"
        }
        client.post("/api/books", json=book_data)

        response = client.delete("/api/books/BK_API_3")
        assert response.status_code == 200

        response = client.get("/api/books/BK_API_3")
        assert response.status_code == 404
