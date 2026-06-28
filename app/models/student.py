"""
学生模型
"""

from datetime import datetime
from typing import List

from sqlalchemy import Column, String, Enum, Integer
from sqlalchemy.orm import relationship

from .base import BaseModel


class Student(BaseModel):
    """学生模型"""

    __tablename__ = "students"

    name = Column(String(50), nullable=False, comment="姓名")
    gender = Column(Enum('男', '女', name='gender_enum'), comment="性别")
    college = Column(String(100), comment="学院")
    major = Column(String(100), comment="专业")
    class_ = Column('class', String(50), comment="班级")
    enrollment_year = Column(Integer, comment="入学年份")

    # 关系定义
    borrow_records = relationship("BorrowRecord", back_populates="student")

    def __repr__(self):
        return f"<Student(id={self.id}, name={self.name}, college={self.college})>"

    @property
    def grade(self) -> str:
        """计算年级"""
        if self.enrollment_year:
            from datetime import datetime
            current_year = datetime.now().year
            return f"{current_year - self.enrollment_year + 1}级"
        return "未知"

    @property
    def total_borrows(self) -> int:
        """总借阅次数"""
        return len(self.borrow_records) if self.borrow_records else 0

    @property
    def active_borrows(self) -> int:
        """当前活跃借阅次数"""
        from app.utils.constants import BORROW_STATUS
        return sum(
            1 for record in self.borrow_records
            if record.status == BORROW_STATUS['ACTIVE']
        )
