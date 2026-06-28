"""
数据导入脚本
"""

import pandas as pd
import sys
from pathlib import Path

# 添加项目根目录到Python路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.student import Student
from app.models.book import Book
from app.models.record import BorrowRecord
from app.utils.logger import logger


def import_students(file_path: str) -> int:
    """导入学生数据"""
    logger.info(f"开始导入学生数据: {file_path}")
    df = pd.read_csv(file_path)

    db = SessionLocal()
    count = 0

    for _, row in df.iterrows():
        student = Student(
            id=row['id'],
            name=row['name'],
            gender=row.get('gender'),
            college=row.get('college'),
            major=row.get('major'),
            class_=row.get('class'),
            enrollment_year=row.get('enrollment_year')
        )
        db.add(student)
        count += 1

    db.commit()
    db.close()
    logger.info(f"成功导入{count}条学生数据")
    return count


def import_books(file_path: str) -> int:
    """导入图书数据"""
    logger.info(f"开始导入图书数据: {file_path}")
    df = pd.read_csv(file_path)

    db = SessionLocal()
    count = 0

    for _, row in df.iterrows():
        book = Book(
            id=row['id'],
            title=row['title'],
            author=row.get('author'),
            publisher=row.get('publisher'),
            publish_year=row.get('publish_year'),
            category=row.get('category'),
            subcategory=row.get('subcategory'),
            isbn=row.get('isbn'),
            price=row.get('price')
        )
        db.add(book)
        count += 1

    db.commit()
    db.close()
    logger.info(f"成功导入{count}条图书数据")
    return count


def import_records(file_path: str) -> int:
    """导入借阅记录"""
    logger.info(f"开始导入借阅记录: {file_path}")
    df = pd.read_csv(file_path)

    db = SessionLocal()
    count = 0

    for _, row in df.iterrows():
        record = BorrowRecord(
            student_id=row['student_id'],
            book_id=row['book_id'],
            borrow_date=pd.to_datetime(row['borrow_date']).date(),
            return_date=pd.to_datetime(row['return_date']).date() if pd.notna(row['return_date']) else None,
            due_date=pd.to_datetime(row['due_date']).date(),
            renew_count=row.get('renew_count', 0),
            status=row.get('status', 'active')
        )
        db.add(record)
        count += 1

    db.commit()
    db.close()
    logger.info(f"成功导入{count}条借阅记录")
    return count


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python import_data.py <students|books|records> <file_path>")
        sys.exit(1)

    data_type = sys.argv[1]
    file_path = sys.argv[2]

    if data_type == "students":
        import_students(file_path)
    elif data_type == "books":
        import_books(file_path)
    elif data_type == "records":
        import_records(file_path)
    else:
        print(f"未知数据类型: {data_type}")
        sys.exit(1)
