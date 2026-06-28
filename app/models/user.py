"""
用户模型
"""

from sqlalchemy import Column, String, Boolean
from sqlalchemy.orm import relationship

from .base import BaseModel


class User(BaseModel):
    """系统用户模型"""

    __tablename__ = "users"

    username = Column(String(50), unique=True, nullable=False, comment="用户名")
    password_hash = Column(String(255), nullable=False, comment="密码哈希")
    email = Column(String(100), comment="邮箱")
    role = Column(String(20), default="student", comment="角色")
    is_admin = Column(Boolean, default=False, comment="是否管理员")
    is_active = Column(Boolean, default=True, comment="是否激活")

    def __repr__(self):
        return f"<User(id={self.id}, username={self.username}, role={self.role})>"

    @property
    def is_authenticated(self) -> bool:
        """是否已认证"""
        return self.is_active

    @property
    def is_anonymous(self) -> bool:
        """是否匿名"""
        return False

    @property
    def is_superuser(self) -> bool:
        """是否超级用户"""
        return self.is_admin

    def can_view(self) -> bool:
        """是否有查看权限"""
        return self.is_active

    def can_edit(self) -> bool:
        """是否有编辑权限"""
        return self.is_admin

    def can_manage_users(self) -> bool:
        """是否有用户管理权限"""
        return self.is_admin
