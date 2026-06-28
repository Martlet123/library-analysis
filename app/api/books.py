"""
图书管理API
"""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.book import Book
from app.schemas.book import BookCreate, BookResponse, BookUpdate
from app.services.book_service import BookService
from app.utils.logger import logger

router = APIRouter(prefix="/api/books", tags=["图书管理"])


@router.get("", response_model=dict)
def get_books(
    category: str = Query(None, description="分类筛选"),
    keyword: str = Query(None, description="关键词搜索"),
    page: int = Query(1, ge=1, description="页码"),
    size: int = Query(20, ge=1, le=100, description="每页大小"),
    db: Session = Depends(get_db)
):
    """获取图书列表

    - **category**: 分类筛选
    - **keyword**: 关键词搜索
    - **page**: 页码
    - **size**: 每页大小
    """
    service = BookService(db)
    books = service.get_books(
        category=category,
        keyword=keyword,
        skip=(page - 1) * size,
        limit=size
    )

    return {
        "items": books,
        "total": len(books),
        "page": page,
        "size": size
    }


@router.get("/popular", response_model=dict)
def get_popular_books(
    limit: int = Query(10, ge=1, le=50, description="返回数量"),
    db: Session = Depends(get_db)
):
    """获取热门图书

    - **limit**: 返回数量
    """
    service = BookService(db)
    books = service.get_popular_books(limit=limit)

    return {"items": books, "total": len(books)}


@router.get("/{book_id}", response_model=BookResponse)
def get_book(book_id: str, db: Session = Depends(get_db)):
    """获取单个图书详情

    - **book_id**: 图书ID
    """
    service = BookService(db)
    book = service.get_book(book_id)

    if not book:
        raise HTTPException(status_code=404, detail="图书不存在")

    return book


@router.post("", response_model=BookResponse, status_code=201)
def create_book(
    book_data: BookCreate,
    db: Session = Depends(get_db)
):
    """创建图书

    - **book_data**: 图书数据
    """
    service = BookService(db)

    # 检查ISBN是否已存在
    if book_data.isbn:
        existing = service.get_book(book_data.isbn)
        if existing:
            raise HTTPException(status_code=400, detail="ISBN已存在")

    book = service.create_book(book_data.dict())
    return book


@router.put("/{book_id}", response_model=BookResponse)
def update_book(
    book_id: str,
    book_data: BookUpdate,
    db: Session = Depends(get_db)
):
    """更新图书

    - **book_id**: 图书ID
    - **book_data**: 更新数据
    """
    service = BookService(db)
    book = service.update_book(book_id, book_data.dict())

    if not book:
        raise HTTPException(status_code=404, detail="图书不存在")

    return book


@router.delete("/{book_id}")
def delete_book(
    book_id: str,
    db: Session = Depends(get_db)
):
    """删除图书

    - **book_id**: 图书ID
    """
    service = BookService(db)
    success = service.delete_book(book_id)

    if not success:
        raise HTTPException(status_code=404, detail="图书不存在")

    return {"message": "删除成功"}
