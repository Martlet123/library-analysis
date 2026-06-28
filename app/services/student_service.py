"""
学生服务
"""

from typing import List, Optional

from app.models.student import Student
from app.utils.logger import logger


class StudentService:
    """学生服务"""

    def __init__(self, db):
        """初始化学生服务

        Args:
            db: 数据库会话
        """
        self.db = db
        logger.info("学生服务初始化完成")

    def get_students(
        self,
        college: Optional[str] = None,
        major: Optional[str] = None,
        skip: int = 0,
        limit: int = 100
    ) -> List[Student]:
        """获取学生列表

        Args:
            college: 学院筛选
            major: 专业筛选
            skip: 跳过数量
            limit: 返回数量

        Returns:
            学生列表
        """
        query = self.db.query(Student).filter(Student.is_active == True)

        if college:
            query = query.filter(Student.college == college)
        if major:
            query = query.filter(Student.major == major)

        return query.offset(skip).limit(limit).all()

    def get_student(self, student_id: str) -> Optional[Student]:
        """获取单个学生

        Args:
            student_id: 学号

        Returns:
            学生对象，不存在则返回None
        """
        return self.db.query(Student).filter(
            Student.id == student_id,
            Student.is_active == True
        ).first()

    def create_student(self, student_data: dict) -> Student:
        """创建学生

        Args:
            student_data: 学生数据字典

        Returns:
            创建的学生对象
        """
        student = Student(**student_data)
        self.db.add(student)
        self.db.commit()
        self.db.refresh(student)

        logger.info(f"创建学生: {student.name}")
        return student

    def update_student(
        self,
        student_id: str,
        student_data: dict
    ) -> Optional[Student]:
        """更新学生

        Args:
            student_id: 学号
            student_data: 更新数据

        Returns:
            更新后的学生对象
        """
        student = self.get_student(student_id)
        if not student:
            return None

        for key, value in student_data.items():
            setattr(student, key, value)

        self.db.commit()
        self.db.refresh(student)

        logger.info(f"更新学生: {student.name}")
        return student

    def delete_student(self, student_id: str) -> bool:
        """删除学生（软删除）

        Args:
            student_id: 学号

        Returns:
            是否成功
        """
        student = self.get_student(student_id)
        if not student:
            return False

        student.is_active = False
        self.db.commit()

        logger.info(f"删除学生: {student.name}")
        return True
