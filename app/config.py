"""
配置管理模块

从环境变量或配置文件中加载应用配置
"""

from typing import List
from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    """应用配置类"""

    # 应用设置
    APP_NAME: str = "library-analysis"
    APP_ENV: str = "development"
    DEBUG: bool = True
    SECRET_KEY: str = "change-me-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # 数据库
    DATABASE_URL: str = "postgresql://user:password@localhost:5432/library_analysis"
    REDIS_URL: str = "redis://localhost:6379/0"
    TEST_DATABASE_URL: str = "postgresql://testuser:testpass@localhost:5433/library_analysis_test"

    # 分析设置
    RECOMMENDATION_TOP_N: int = 10
    ANALYSIS_CACHE_TTL: int = 3600

    # 文件上传
    MAX_UPLOAD_SIZE: int = 10485760
    ALLOWED_EXTENSIONS: List[str] = Field(default_factory=lambda: [".xlsx", ".csv"])

    # 跨域
    ALLOWED_ORIGINS: List[str] = Field(default_factory=lambda: ["*"])

    class Config:
        env_file = ".env"


def get_database_url() -> str:
    """获取数据库URL，测试环境使用SQLite"""
    import os
    if os.getenv("TESTING") == "1" or os.getenv("APP_ENV") == "testing":
        return settings.TEST_DATABASE_URL
    return settings.DATABASE_URL


# 创建全局配置实例
settings = Settings()
