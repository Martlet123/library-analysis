"""
数据库种子数据脚本

向数据库插入示例数据用于开发和测试
"""

from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app.models.base import Base
from app.models.student import Student
from app.models.book import Book
from app.models.record import BorrowRecord
from app.core.security import hash_password
from app.models.user import User
from datetime import date
import random


def seed_students(db: Session):
    """插入示例学生数据"""
    students_data = [
        {"id": "2021001", "name": "张三", "gender": "男", "college": "计算机学院", "major": "计算机科学与技术", "class_": "1班", "enrollment_year": 2021},
        {"id": "2021002", "name": "李四", "gender": "女", "college": "计算机学院", "major": "软件工程", "class_": "2班", "enrollment_year": 2021},
        {"id": "2021003", "name": "王五", "gender": "男", "college": "计算机学院", "major": "人工智能", "class_": "1班", "enrollment_year": 2021},
        {"id": "2021004", "name": "赵六", "gender": "女", "college": "文学院", "major": "汉语言文学", "class_": "1班", "enrollment_year": 2021},
        {"id": "2021005", "name": "孙七", "gender": "男", "文学院", "汉语", "class_": "2班", "enrollment_year": 2021},
    ]

    for data in students_data:
        student = Student(**data)
        db.add(student)

    db.commit()
    print(f"插入 {len(students_data)} 条学生数据")


def seed_books(db: Session):
    """插入示例图书数据"""
    books_data = [
        {"id": "BK001", "title": "Python编程从入门到实践", "author": "埃里克·马瑟斯", "publisher": "人民邮电出版社", "publish_year": 2022, "category": "工业技术", "subcategory": "计算机", "isbn": "9787115545381", "price": 89.00},
        {"id": "BK002", "title": "算法导论", "author": "Thomas H. Corman", "publisher": "机械工业出版社", "publish_year": 2023, "category": "工业技术", "subcategory": "计算机", "isbn": "9787111711259", "price": 139.00},
        {"id": "BK003", "title": "百年孤独", "author": "加西亚·马尔克斯", "publisher": "北京十月文艺出版社", "publish_year": 2021, "category": "文学", "subcategory": "小说", "isbn": "9787539996446", "price": 55.00},
        {"id": "BK004", "title": "红楼梦", "author": "曹雪芹", "publisher": "人民文学出版社", "publish_year": 2022, "category": "文学", "subcategory": "古典文学", "isbn": "9787020010156", "price": 88.00},
        {"id": "BK005", "title": "高等数学", "author": "同济大学", "publisher": "高等教育出版社", "publish_year": 2023, "category": "自然科学", "subcategory": "数学", "isbn": "9787040596648", "price": 55.00},
    ]

    for data in books_data:
        book = Book(**data)
        db.add(book)

    db.commit()
    print(f"插入 {len(books_data)} 条图书数据")


def seed_records(db: Session):
    """插入示例借阅记录"""
    records_data = [
        {"student_id": "2021001", "book_id": "BK001", "borrow_date": date(2024, 1, 15), "due_date": date(2024, 2, 15), "return_date": date(2024, 2, 10), "renew_count": 0, "status": "returned"},
        {"student_id": "2021001", "book_id": "BK002", "borrow_date": date(2024, 1, 20), "due_date": date(2024, 2, 20), "return_date": date(2024, 2, 18), "renew_count": 1, "status": "returned"},
        {"student_id": "2021002", "book_id": "BK001", "borrow_date": date(2024, 1, 10), "due_date": date(2024, 2, 10), "return_date": date(2024, 2, 5), "renew_count": 0, "status": "returned"},
        {"student_id": "2021002", "book_id": "BK003", "borrow_date": date(2024, 2, 1), "due_date": date(2024, 3, 1), "return_date": date(2024, 2, 25), "renew_count": 0, "status": "returned"},
        {"student_id": "2021003", "book_id": "BK002", "borrow_date": date(2024, 1, 5), "due_date": date(2024, 2, 5), "return_date": date(2024, 2, 1), "renew_count": 0, "status": "returned"},
    ]

    for data in records_data:
        record = BorrowRecord(**data)
        db.add(record)

    db.commit()
    print(f"插入 {len(records_data)} 条借阅记录")


def seed_users(db: Session):
    """插入示例用户数据"""
    users_data = [
        {"id": "1", "username": "admin", "password_hash": hash_password("admin123"), "email": "admin@example.com", "role": "admin", "is_admin": True},
        {"id": "2", "username": "user1", "password_hash": hash_password("user123"), "email": "user1@example.com", "role": "student", "is_admin": False},
    ]

    for data in users_data:
        user = User(**data)
        db.add(user)

    db.commit()
    print(f"插入 {len(users_data)} 条用户数据")


def seed_all():
    """插入所有种子数据"""
    db = SessionLocal()
    try:
        seed_students(db)
        seed_books(db)
        seed_records(db)
        seed_users(db)
        print("种子数据插入完成")
    finally:
        db.close()


if __name__ == "__main__":
    seed_all()
