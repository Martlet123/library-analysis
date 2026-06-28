"""
应用入口

提供FastAPI应用实例和启动配置
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.core.exceptions import ExceptionHandler

# 创建FastAPI应用实例
app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0",
    description="图书馆借阅记录学生阅读偏好分析系统API",
    docs_url="/docs",
    redoc_url="/redoc"
)

# 配置CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册异常处理器
app.exception_handler(Exception)(ExceptionHandler.handle_general)

# 导入并注册API路由
from app.api import auth, students, books, records, analysis, reports, admin

app.include_router(auth.router)
app.include_router(students.router)
app.include_router(books.router)
app.include_router(records.router)
app.include_router(analysis.router)
app.include_router(reports.router)
app.include_router(admin.router)

@app.get("/")
async def root():
    """应用根路径"""
    return {
        "message": "欢迎来到图书馆借阅记录学生阅读偏好分析系统",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health")
async def health_check():
    """健康检查接口"""
    return {"status": "healthy"}
