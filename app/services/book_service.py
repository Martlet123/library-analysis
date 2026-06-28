"""
图书服务
"""

from typing import List, Optional

from app.models.book import Book
from app.utils.logger import logger


class BookService:
    """图书服务"""

    def __init__(self, db):
        """初始化图书服务

        Args:
            db: 数据库会话
        """
        self.db = db
        logger.info("图书服务初始化完成")

    def get_books(
        self,
        category: Optional[str] = None,
        author: Optional[str] = None,
        keyword: Optional[str] = None,
        skip: int = 0,
        limit: int = 100
    ) -> List[Book]:
        """获取图书列表

        Args:
            category: 分类筛选
            author: 作者筛选
            keyword: 关键词搜索
            skip: 跳过数量
            limit: 返回数量

        Returns:
            图书列表
        """
        query = self.db.query(Book).filter(Book.is_active == True)

        if category:
            query = query.filter(Book.category == category)
        if author:
            query = query.filter(Book.author == author)
        if keyword:
            query = query.filter(Book.title.contains(keyword))

        return query.offset(skip).limit(limit).all()

    def get_book(self, book_id: str) -> Optional[Book]:
        """获取单个图书

        Args:
            book_id: 图书ID

        Returns:
            图书对象，不存在则返回None
        """
        return self.db.query(Book).filter(
            Book.id == book_id,
            Book.is_active == True
        ).first()

    def get_popular_books(self, limit: int = 10) -> List[Book]:
        """获取热门图书

        Args:
            limit: 返回数量

        Returns:
            热门图书列表
        """
        return (
            self.db.query(Book)
            .filter(Book.is_active == True)
            .order_by(Book.id)
            .limit(limit)
            .all()
        )

    def create_book(self, book_data: dict) -> Book:
        """创建图书

        Args:
            book_data: 图书数据字典

        Returns:
            创建的图书对象
        """
        book = Book(**book_data)
        self.db.add(book)
        self.db.commit()
        self.db.refresh(book)

        logger.info(f"创建图书: {book.title}")
        return book

    def update_book(self, book_id: str, book_data: dict) -> Optional[Book]:
        """更新图书

        Args:
            book_id: 图书ID
            book_data: 更新数据

        Returns:
            更新后的图书对象
        """
        book = self.get_book(book_id)
        if not book:
            return None

        for key, value in book_data.items():
            setattr(book, key, value)

        self.db.commit()
        self.db.refresh(book)

        logger.info(f"更新图书: {book.title}")
        return book

    def delete_book(self, book_id: str) -> bool:
        """删除图书（软删除）

        Args:
            book_id: 图书ID

        Returns:
            是否成功
        """
        book = self.get_book(book_id)
        if not book:
            return False

        book.is_active = False
        self.db.commit()

        logger.info(f"删除图书: {book.title}")
        return True
