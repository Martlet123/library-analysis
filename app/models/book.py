"""
图书模型
"""

from sqlalchemy import Column, String, Float, Integer
from sqlalchemy.orm import relationship

from .base import BaseModel


class Book(BaseModel):
    """图书模型"""

    __tablename__ = "books"

    title = Column(String(200), nullable=False, comment="书名")
    author = Column(String(100), comment="作者")
    publisher = Column(String(100), comment="出版社")
    publish_year = Column(Integer, comment="出版年份")
    category = Column(String(50), comment="分类")
    subcategory = Column(String(50), comment="子分类")
    isbn = Column(String(20), comment="ISBN")
    price = Column(Float, comment="价格")

    # 关系定义
    borrow_records = relationship("BorrowRecord", back_populates="book")

    def __repr__(self):
        return f"<Book(id={self.id}, title={self.title})>"

    @property
    def total_borrows(self) -> int:
        """总借阅次数"""
        return len(self.borrow_records) if self.borrow_records else 0

    @property
    def is_popular(self) -> bool:
        """是否热门（借阅超过10次）"""
        return self.total_borrows > 10
