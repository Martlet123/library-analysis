"""
报告接口API
"""

from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.analysis import ReadingAnalysis, GroupAnalysis
from app.services.analysis_service import AnalysisService
from app.services.report_service import ReportService
from app.utils.logger import logger

router = APIRouter(prefix="/api/reports", tags=["报告"])


@router.get("/student/{student_id}")
def get_reading_report(
    student_id: str,
    format: str = Query("json", description="报告格式"),
    db: Session = Depends(get_db)
):
    """生成学生阅读报告

    - **student_id**: 学号
    - **format**: 报告格式 (json, pdf, excel)
    """
    analysis_service = AnalysisService(db)
    report_service = ReportService()

    try:
        analysis = analysis_service.analyze_student(student_id)

        # 转换为字典
        analysis_dict = {
            "total_borrows": analysis.total_borrows,
            "reading_score": analysis.reading_score,
            "recommendations": []
        }

        report = report_service.generate_reading_report(student_id, analysis_dict)

        if format == "pdf":
            # 实际应该生成PDF
            return {"message": "PDF报告生成中..."}
        elif format == "excel":
            # 实际应该生成Excel
            return {"message": "Excel报告生成中..."}
        else:
            return report

    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/group/{college}")
def get_group_report(
    college: str,
    db: Session = Depends(get_db)
):
    """生成群体报告

    - **college**: 学院
    """
    analysis_service = AnalysisService(db)
    report_service = ReportService()

    try:
        results = analysis_service.analyze_group(college=college)

        group_data = {
            "total_members": results[0].total_students if results else 0,
            "total_borrows": results[0].total_borrows if results else 0,
            "category_distribution": {},
            "top_books": [],
            "trends": {}
        }

        report = report_service.generate_group_report(college, group_data)
        return report

    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))
