"""
图书Schema
"""

from typing import Optional
from datetime import datetime
from pydantic import BaseModel, Field


class BookBase(BaseModel):
    """图书基础Schema"""
    title: str = Field(..., min_length=1, max_length=200, description="书名")
    author: Optional[str] = Field(None, description="作者")
    publisher: Optional[str] = Field(None, description="出版社")
    publish_year: Optional[int] = Field(None, description="出版年份")
    category: Optional[str] = Field(None, description="分类")
    subcategory: Optional[str] = Field(None, description="子分类")
    isbn: Optional[str] = Field(None, description="ISBN")
    price: Optional[float] = Field(None, description="价格")


class BookCreate(BookBase):
    """创建图书Schema"""
    id: str = Field(..., min_length=1, max_length=20, description="图书ID")


class BookUpdate(BaseModel):
    """更新图书Schema"""
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    author: Optional[str] = None
    publisher: Optional[str] = None
    publish_year: Optional[int] = None
    category: Optional[str] = None
    subcategory: Optional[str] = None
    isbn: Optional[str] = None
    price: Optional[float] = None


class BookResponse(BookBase):
    """图书响应Schema"""
    id: str
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    is_active: bool = True

    class Config:
        from_attributes = True
