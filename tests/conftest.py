"""
测试夹具配置
"""

import os
import pytest


def pytest_configure(config):
    """pytest 配置钩子"""
    os.environ["TESTING"] = "1"
    os.environ["APP_ENV"] = "testing"


@pytest.fixture(scope="session")
def anyio_backend():
    return "asyncio"
