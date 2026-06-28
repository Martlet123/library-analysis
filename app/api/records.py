"""
借阅记录API
"""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.record import BorrowRecord
from app.schemas.record import BorrowRecordCreate, BorrowRecordResponse
from app.services.data_processor import DataProcessor
from app.utils.logger import logger

router = APIRouter(prefix="/api/records", tags=["借阅记录"])


@router.get("", response_model=dict)
def get_records(
    student_id: str = Query(None, description="学号筛选"),
    book_id: str = Query(None, description="图书ID筛选"),
    page: int = Query(1, ge=1, description="页码"),
    size: int = Query(20, ge=1, le=100, description="每页大小"),
    db: Session = Depends(get_db)
):
    """获取借阅记录列表

    - **student_id**: 学号筛选
    - **book_id**: 图书ID筛选
    - **page**: 页码
    - **size**: 每页大小
    """
    query = db.query(BorrowRecord).filter(BorrowRecord.is_active == True)

    if student_id:
        query = query.filter(BorrowRecord.student_id == student_id)
    if book_id:
        query = query.filter(BorrowRecord.book_id == book_id)

    total = query.count()
    records = query.offset((page - 1) * size).limit(size).all()

    return {
        "items": records,
        "total": total,
        "page": page,
        "size": size
    }


@router.post("", response_model=BorrowRecordResponse, status_code=201)
def create_record(
    record_data: BorrowRecordCreate,
    db: Session = Depends(get_db)
):
    """创建借阅记录

    - **record_data**: 借阅记录数据
    """
    record = BorrowRecord(**record_data.dict())
    db.add(record)
    db.commit()
    db.refresh(record)

    logger.info(f"创建借阅记录: 学号={record.student_id}, 图书ID={record.book_id}")
    return record


@router.post("/import", response_model=dict)
def import_records(file_path: str = Query(..., description="文件路径")):
    """批量导入借阅记录

    - **file_path**: 文件路径
    """
    processor = DataProcessor()
    count = processor.import_records(file_path)

    return {"message": f"成功导入{count}条记录", "count": count}
