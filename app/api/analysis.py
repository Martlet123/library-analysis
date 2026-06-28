"""
分析接口API
"""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.analysis import ReadingAnalysis, GroupAnalysis, BookRecommendation
from app.services.analysis_service import AnalysisService
from app.services.recommendation_service import RecommendationService
from app.utils.logger import logger

router = APIRouter(prefix="/api/analysis", tags=["分析"])


@router.get("/student/{student_id}", response_model=ReadingAnalysis)
def get_student_analysis(
    student_id: str,
    db: Session = Depends(get_db)
):
    """获取学生阅读分析

    - **student_id**: 学号
    """
    service = AnalysisService(db)

    try:
        analysis = service.analyze_student(student_id)
        return analysis
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/group", response_model=dict)
def get_group_analysis(
    college: str = Query(None, description="学院筛选"),
    major: str = Query(None, description="专业筛选"),
    db: Session = Depends(get_db)
):
    """获取群体分析

    - **college**: 学院筛选
    - **major**: 专业筛选
    """
    service = AnalysisService(db)
    results = service.analyze_group(college=college, major=major)

    return {"items": results, "total": len(results)}


@router.get("/recommend/{student_id}", response_model=dict)
def get_recommendations(
    student_id: str,
    top_n: int = Query(10, ge=1, le=50, description="推荐数量"),
    db: Session = Depends(get_db)
):
    """获取推荐图书

    - **student_id**: 学号
    - **top_n**: 推荐数量
    """
    analysis_service = AnalysisService(db)
    rec_service = RecommendationService(top_n=top_n)

    try:
        analysis = analysis_service.analyze_student(student_id)
        # 简化处理，实际应该查询更多数据
        recommendations = []

        return {
            "student_id": student_id,
            "recommendations": recommendations,
            "total": len(recommendations)
        }
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))
