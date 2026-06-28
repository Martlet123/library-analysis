"""
认证相关API
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.core.security import create_access_token, verify_password
from app.schemas.user import LoginRequest, Token, UserResponse
from app.models.user import User
from app.utils.logger import logger

router = APIRouter(prefix="/api/auth", tags=["认证"])


@router.post("/login", response_model=Token)
async def login(login_data: LoginRequest, db: Session = Depends(get_db)):
    """用户登录

    - **username**: 用户名
    - **password**: 密码
    """
    # 查找用户
    user = db.query(User).filter(User.username == login_data.username).first()

    if not user or not verify_password(login_data.password, user.password_hash):
        logger.warning(f"登录失败: {login_data.username}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或密码错误",
        )

    # 创建令牌
    access_token = create_access_token(data={"sub": user.id})

    logger.info(f"用户登录成功: {login_data.username}")
    return {"access_token": access_token, "token_type": "bearer"}


@router.get("/me", response_model=UserResponse)
async def get_current_user_info(
    db: Session = Depends(get_db),
    # current_user: User = Depends(get_current_user)
):
    """获取当前用户信息"""
    # 暂时返回示例，实际需要依赖注入
    return {
        "id": "1",
        "username": "demo",
        "email": "demo@example.com",
        "role": "admin",
        "is_admin": True,
        "is_active": True
    }
