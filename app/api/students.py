"""
学生管理API
"""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.student import Student
from app.schemas.student import StudentCreate, StudentResponse, StudentUpdate
from app.services.student_service import StudentService
from app.utils.logger import logger

router = APIRouter(prefix="/api/students", tags=["学生管理"])


@router.get("")
def get_students(
    college: str = Query(None, description="学院筛选"),
    major: str = Query(None, description="专业筛选"),
    page: int = Query(1, ge=1, description="页码"),
    size: int = Query(20, ge=1, le=100, description="每页大小"),
    db: Session = Depends(get_db)
):
    """获取学生列表

    - **college**: 学院筛选
    - **major**: 专业筛选
    - **page**: 页码
    - **size**: 每页大小
    """
    service = StudentService(db)
    students = service.get_students(
        college=college,
        major=major,
        skip=(page - 1) * size,
        limit=size
    )

    return {
        "items": students,
        "total": len(students),
        "page": page,
        "size": size
    }


@router.get("/{student_id}", response_model=StudentResponse)
def get_student(student_id: str, db: Session = Depends(get_db)):
    """获取单个学生详情

    - **student_id**: 学号
    """
    service = StudentService(db)
    student = service.get_student(student_id)

    if not student:
        raise HTTPException(status_code=404, detail="学生不存在")

    return student


@router.post("", response_model=StudentResponse, status_code=201)
def create_student(
    student_data: StudentCreate,
    db: Session = Depends(get_db)
):
    """创建学生

    - **student_data**: 学生数据
    """
    service = StudentService(db)

    # 检查学号是否已存在
    existing = service.get_student(student_data.id)
    if existing:
        raise HTTPException(status_code=400, detail="学号已存在")

    student = service.create_student(student_data.dict())
    return student


@router.put("/{student_id}", response_model=StudentResponse)
def update_student(
    student_id: str,
    student_data: StudentUpdate,
    db: Session = Depends(get_db)
):
    """更新学生

    - **student_id**: 学号
    - **student_data**: 更新数据
    """
    service = StudentService(db)
    student = service.update_student(student_id, student_data.dict())

    if not student:
        raise HTTPException(status_code=404, detail="学生不存在")

    return student


@router.delete("/{student_id}")
def delete_student(
    student_id: str,
    db: Session = Depends(get_db)
):
    """删除学生

    - **student_id**: 学号
    """
    service = StudentService(db)
    success = service.delete_student(student_id)

    if not success:
        raise HTTPException(status_code=404, detail="学生不存在")

    return {"message": "删除成功"}
