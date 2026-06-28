"""
自定义异常模块

定义应用级别的异常类和处理逻辑
"""


from datetime import datetime
from fastapi.responses import JSONResponse


class AppException(Exception):
    """应用基础异常"""

    def __init__(self, message: str, code: str = "UNKNOWN_ERROR"):
        self.message = message
        self.code = code
        super().__init__(self.message)


class DataValidationError(AppException):
    """数据验证异常"""
    pass


class AnalysisError(AppException):
    """分析过程异常"""
    pass


class StudentNotFoundError(AppException):
    """学生不存在异常"""
    pass


class BookNotFoundError(AppException):
    """图书不存在异常"""
    pass


class RecordNotFoundError(AppException):
    """借阅记录不存在异常"""
    pass


class AuthenticationError(AppException):
    """认证失败异常"""
    pass


class PermissionError(AppException):
    """权限不足异常"""
    pass


class ExceptionHandler:
    """异常处理器"""

    @staticmethod
    async def handle_general(request, exc: Exception):
        """处理所有异常"""

        if isinstance(exc, AppException):
            return JSONResponse(
                status_code=422,
                content={
                    "code": exc.code,
                    "message": exc.message,
                    "timestamp": datetime.utcnow().isoformat()
                }
            )

        # 未预期的异常
        return JSONResponse(
            status_code=500,
            content={
                "code": "INTERNAL_ERROR",
                "message": "服务器内部错误",
                "detail": str(exc),
                "timestamp": datetime.utcnow().isoformat()
            }
        )
