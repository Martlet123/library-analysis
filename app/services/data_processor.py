"""
数据处理服务
"""

from typing import List, Dict, Any, Optional
import pandas as pd
from datetime import datetime

from app.utils.logger import logger


class DataProcessor:
    """数据处理服务"""

    def __init__(self):
        """初始化数据处理服务"""
        logger.info("数据处理服务初始化完成")

    def import_students(self, file_path: str) -> int:
        """从Excel/CSV导入学生数据

        Args:
            file_path: 文件路径

        Returns:
            导入的学生数量
        """
        try:
            # 根据文件类型读取数据
            if file_path.endswith('.csv'):
                df = pd.read_csv(file_path, encoding='utf-8')
            else:
                df = pd.read_excel(file_path)

            logger.info(f"成功读取{len(df)}条学生数据")
            return len(df)
        except Exception as e:
            logger.error(f"导入学生数据失败: {e}")
            raise

    def import_books(self, file_path: str) -> int:
        """从Excel/CSV导入图书数据

        Args:
            file_path: 文件路径

        Returns:
            导入的图书数量
        """
        try:
            if file_path.endswith('.csv'):
                df = pd.read_csv(file_path, encoding='utf-8')
            else:
                df = pd.read_excel(file_path)

            logger.info(f"成功读取{len(df)}条图书数据")
            return len(df)
        except Exception as e:
            logger.error(f"导入图书数据失败: {e}")
            raise

    def import_records(self, file_path: str) -> int:
        """从Excel/CSV导入借阅记录数据

        Args:
            file_path: 文件路径

        Returns:
            导入的记录数量
        """
        try:
            if file_path.endswith('.csv'):
                df = pd.read_csv(file_path, encoding='utf-8')
            else:
                df = pd.read_excel(file_path)

            logger.info(f"成功读取{len(df)}条借阅记录")
            return len(df)
        except Exception as e:
            logger.error(f"导入借阅记录失败: {e}")
            raise

    def clean_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """清洗数据

        Args:
            df: 待清洗的DataFrame

        Returns:
            清洗后的DataFrame
        """
        # 删除重复行
        df = df.drop_duplicates()

        # 填充缺失值
        df = df.fillna('')

        # 转换日期列
        for col in ['borrow_date', 'return_date', 'due_date']:
            if col in df.columns:
                df[col] = pd.to_datetime(df[col], errors='coerce')

        logger.info("数据清洗完成")
        return df

    def export_report(self, data: Dict[str, Any], output_path: str) -> bool:
        """导出数据为报告

        Args:
            data: 报告数据
            output_path: 输出路径

        Returns:
            是否成功
        """
        try:
            if output_path.endswith('.csv'):
                pd.DataFrame(data).to_csv(output_path, index=False, encoding='utf-8')
            elif output_path.endswith('.xlsx'):
                pd.DataFrame(data).to_excel(output_path, index=False)
            else:
                raise ValueError("不支持的文件格式")

            logger.info(f"报告导出成功: {output_path}")
            return True
        except Exception as e:
            logger.error(f"导出报告失败: {e}")
            raise
