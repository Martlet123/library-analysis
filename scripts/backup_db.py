"""
数据库备份脚本
"""

import subprocess
import datetime
from pathlib import Path


def backup_database(backup_dir: str = "backups") -> str:
    """备份数据库

    Args:
        backup_dir: 备份目录

    Returns:
        备份文件路径
    """
    # 创建备份目录
    backup_path = Path(backup_dir)
    backup_path.mkdir(exist_ok=True)

    # 生成备份文件名
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"backup_{timestamp}.sql"
    filepath = backup_path / filename

    # 执行备份
    subprocess.run([
        "docker", "exec", "library-analysis-db",
        "pg_dump", "-U", "user", "library_analysis"
    ], stdout=open(filepath, "w"))

    print(f"数据库备份完成: {filepath}")
    return str(filepath)


if __name__ == "__main__":
    backup_database()
