"""
数据处理服务测试

测试 DataProcessor 的导入、清洗、导出功能
"""

import os
import pytest
import pandas as pd

from app.services.data_processor import DataProcessor

SAMPLE_DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "data")


class TestDataProcessorInit:
    """初始化测试"""

    def test_create_processor(self):
        """可以正常创建实例"""
        processor = DataProcessor()
        assert processor is not None


class TestImportStudents:
    """导入学生数据测试"""

    def test_import_students_from_csv(self):
        """从 CSV 正确读取学生数据"""
        processor = DataProcessor()
        file_path = os.path.join(SAMPLE_DATA_DIR, "sample_students.csv")
        count = processor.import_students(file_path)
        assert count == 10

    def test_import_students_nonexistent_file(self):
        """不存在的文件应抛出异常"""
        processor = DataProcessor()
        with pytest.raises(FileNotFoundError):
            processor.import_students("/nonexistent/file.csv")


class TestImportBooks:
    """导入图书数据测试"""

    def test_import_books_from_csv(self):
        """从 CSV 正确读取图书数据"""
        processor = DataProcessor()
        file_path = os.path.join(SAMPLE_DATA_DIR, "sample_books.csv")
        count = processor.import_books(file_path)
        assert count == 15

    def test_import_books_nonexistent_file(self):
        """不存在的文件应抛出异常"""
        processor = DataProcessor()
        with pytest.raises(FileNotFoundError):
            processor.import_books("/nonexistent/file.csv")


class TestImportRecords:
    """导入借阅记录测试"""

    def test_import_records_from_csv(self):
        """从 CSV 正确读取借阅记录"""
        processor = DataProcessor()
        file_path = os.path.join(SAMPLE_DATA_DIR, "sample_records.csv")
        count = processor.import_records(file_path)
        assert count == 50

    def test_import_records_nonexistent_file(self):
        """不存在的文件应抛出异常"""
        processor = DataProcessor()
        with pytest.raises(FileNotFoundError):
            processor.import_records("/nonexistent/file.csv")


class TestCleanData:
    """数据清洗测试"""

    def test_drop_duplicates(self):
        """删除重复行"""
        processor = DataProcessor()
        df = pd.DataFrame({"a": [1, 1, 2], "b": ["x", "x", "y"]})
        cleaned = processor.clean_data(df)
        assert len(cleaned) == 2

    def test_fill_na(self):
        """填充缺失值为空字符串"""
        processor = DataProcessor()
        df = pd.DataFrame({"a": [1, None, 3], "b": ["x", "y", None]})
        cleaned = processor.clean_data(df)
        assert cleaned["a"][1] == ""
        assert cleaned["b"][2] == ""

    def test_convert_dates(self):
        """转换日期列为 datetime"""
        processor = DataProcessor()
        df = pd.DataFrame({
            "borrow_date": ["2024-01-15", "2024-02-20"],
            "name": ["A", "B"]
        })
        cleaned = processor.clean_data(df)
        assert pd.api.types.is_datetime64_any_dtype(cleaned["borrow_date"])


class TestExportReport:
    """报告导出测试"""

    def test_export_to_csv(self, tmp_path):
        """导出为 CSV"""
        processor = DataProcessor()
        output_path = str(tmp_path / "test_report.csv")
        data = {"name": ["A", "B"], "value": [1, 2]}
        result = processor.export_report(data, output_path)
        assert result is True
        assert os.path.exists(output_path)
        # 验证内容
        df = pd.read_csv(output_path)
        assert len(df) == 2

    def test_export_to_excel(self, tmp_path):
        """导出为 Excel"""
        processor = DataProcessor()
        output_path = str(tmp_path / "test_report.xlsx")
        data = {"name": ["A", "B"], "value": [1, 2]}
        result = processor.export_report(data, output_path)
        assert result is True
        assert os.path.exists(output_path)

    def test_export_invalid_format(self):
        """不支持的文件格式应抛出异常"""
        processor = DataProcessor()
        data = {"a": [1]}
        with pytest.raises(ValueError, match="不支持的文件格式"):
            processor.export_report(data, "report.txt")
