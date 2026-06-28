"""
借阅记录模型
"""

from datetime import date

from sqlalchemy import Column, String, Date, Integer, ForeignKey
from sqlalchemy.orm import relationship

from .base import BaseModel


class BorrowRecord(BaseModel):
    """借阅记录模型"""

    __tablename__ = "borrow_records"

    student_id = Column(String(20), ForeignKey("students.id"), comment="学号")
    book_id = Column(String(20), ForeignKey("books.id"), comment="图书ID")
    borrow_date = Column(Date, nullable=False, comment="借阅日期")
    return_date = Column(Date, comment="归还日期")
    due_date = Column(Date, nullable=False, comment="应还日期")
    renew_count = Column(Integer, default=0, comment="续借次数")
    status = Column(String(20), default="active", comment="借阅状态")

    # 关系定义
    student = relationship("Student", back_populates="borrow_records")
    book = relationship("Book", back_populates="borrow_records")

    def __repr__(self):
        return f"<BorrowRecord(id={self.id}, student_id={self.student_id}, book_id={self.book_id})>"

    @property
    def is_overdue(self) -> bool:
        """是否逾期"""
        if self.return_date:
            return False
        return date.today() > self.due_date

    @property
    def borrow_duration(self) -> int:
        """借阅时长（天）"""
        end_date = self.return_date or date.today()
        return (end_date - self.borrow_date).days
