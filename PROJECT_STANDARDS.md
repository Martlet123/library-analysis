# 图书馆借阅记录学生阅读偏好分析系统 - 项目规范文档

## 1. 项目概述

### 1.1 项目目标
构建一个基于图书馆借阅数据的学生阅读偏好分析系统，实现以下核心目标：
- 分析学生个人和群体的阅读偏好
- 提供图书推荐和阅读趋势预测
- 为图书馆采购和运营提供数据支持
- 为学生提供个性化的阅读建议

### 1.2 用户群体
- **图书馆管理员**：查看整体统计数据，优化采购决策
- **学生**：查看个人阅读报告，获取推荐
- **院系教师**：了解本院系学生阅读情况
- **系统管理员**：维护系统运行

## 2. 技术栈规范

### 2.1 后端技术栈
```
Python 3.9+
FastAPI 0.100.0+
SQLAlchemy 2.0+
Pandas 2.0+
Scikit-learn 1.3+
Pydantic 2.0+
```

### 2.2 前端技术栈
```
Vue.js 3.3+
Element Plus 2.3+
ECharts 5.4+
Axios 1.4+
```

### 2.3 数据库
```
PostgreSQL 14+ 或 MySQL 8.0+
Redis 7.0+ (缓存)
```

### 2.4 开发工具
```
Docker 20.10+
Docker Compose 2.0+
Git 2.40+
VS Code / PyCharm
```

## 3. 项目结构规范

```
library-analysis/
├── app/
│   ├── __init__.py
│   ├── main.py                 # 应用入口
│   ├── config.py               # 配置管理
│   ├── database.py             # 数据库连接
│   ├── models/                 # 数据模型
│   │   ├── __init__.py
│   │   ├── base.py             # 基类模型
│   │   ├── student.py          # 学生模型
│   │   ├── book.py             # 图书模型
│   │   ├── record.py           # 借阅记录模型
│   │   └── user.py             # 系统用户模型
│   ├── schemas/                # Pydantic模型
│   │   ├── __init__.py
│   │   ├── student.py
│   │   ├── book.py
│   │   ├── record.py
│   │   ├── analysis.py         # 分析结果模型
│   │   └── user.py
│   ├── services/               # 业务逻辑层
│   │   ├── __init__.py
│   │   ├── analysis_service.py # 分析服务
│   │   ├── recommendation_service.py # 推荐服务
│   │   ├── data_processor.py   # 数据处理服务
│   │   ├── student_service.py  # 学生服务
│   │   ├── book_service.py     # 图书服务
│   │   └── report_service.py   # 报告服务
│   ├── api/                    # API路由层
│   │   ├── __init__.py
│   │   ├── deps.py             # 依赖注入
│   │   ├── auth.py             # 认证相关
│   │   ├── students.py         # 学生管理
│   │   ├── books.py            # 图书管理
│   │   ├── records.py          # 借阅记录
│   │   ├── analysis.py         # 分析接口
│   │   ├── reports.py          # 报告接口
│   │   └── admin.py            # 管理接口
│   ├── core/                   # 核心工具
│   │   ├── __init__.py
│   │   ├── security.py         # 安全相关
│   │   ├── config.py           # 配置类
│   │   └── exceptions.py       # 自定义异常
│   ├── utils/                  # 工具函数
│   │   ├── __init__.py
│   │   ├── logger.py           # 日志配置
│   │   ├── decorators.py       # 装饰器
│   │   ├── helpers.py          # 辅助函数
│   │   └── constants.py        # 常量定义
│   └── middleware/             # 中间件
│       ├── __init__.py
│       ├── auth.py             # 认证中间件
│       └── logging.py          # 日志中间件
├── tests/                      # 测试文件
│   ├── __init__.py
│   ├── conftest.py             # pytest配置
│   ├── test_api/               # API测试
│   ├── test_services/          # 服务测试
│   └── test_utils/             # 工具测试
├── scripts/                    # 辅助脚本
│   ├── init_db.py              # 数据库初始化
│   ├── import_data.py          # 数据导入
│   └── backup_db.py            # 数据库备份
├── data/                       # 示例数据
│   ├── sample_students.csv
│   ├── sample_books.csv
│   └── sample_records.csv
├── docs/                       # 文档
│   ├── api.md                  # API文档
│   ├── deployment.md           # 部署文档
│   └── user_guide.md           # 用户指南
├── frontend/                   # 前端代码
│   ├── public/
│   ├── src/
│   │   ├── api/                # API调用
│   │   ├── assets/             # 静态资源
│   │   ├── components/         # 组件
│   │   ├── views/              # 页面
│   │   ├── router/             # 路由
│   │   ├── store/              # 状态管理
│   │   ├── utils/              # 工具函数
│   │   ├── App.vue
│   │   └── main.js
│   ├── package.json
│   └── vite.config.js
├── docker/                     # Docker配置
│   ├── Dockerfile.backend
│   ├── Dockerfile.frontend
│   └── nginx.conf
├── .env.example                # 环境变量示例
├── .gitignore
├── requirements.txt            # Python依赖
├── docker-compose.yml          # 容器编排
├── README.md                   # 项目说明
└── PROJECT_STANDARDS.md        # 本规范文档
```

## 4. 编码规范

### 4.1 Python代码规范

#### 4.1.1 代码格式
- 遵循 **PEP 8** 编码规范
- 使用 **Black** 进行代码格式化（行宽88字符）
- 使用 **isort** 进行import排序
- 使用 **Flake8** 进行代码检查
- 使用 **MyPy** 进行类型检查

#### 4.1.2 类型注解
所有函数必须添加类型注解：
```python
from typing import List, Optional, Dict, Any
from pydantic import BaseModel

def calculate_reading_score(
    borrow_count: int, 
    categories: List[str], 
    avg_duration: Optional[float] = None
) -> Dict[str, Any]:
    """计算阅读分数
    
    Args:
        borrow_count: 借阅次数
        categories: 图书类别列表
        avg_duration: 平均借阅时长（天）
    
    Returns:
        包含分数和等级的字典
    """
    pass
```

#### 4.1.3 文档字符串
所有公共模块、类、函数必须添加文档字符串：
```python
"""
学生阅读偏好分析模块

提供学生阅读行为分析、偏好识别和推荐功能
"""

class ReadingPreferenceAnalyzer:
    """阅读偏好分析器
    
    Attributes:
        model: 机器学习模型
        config: 分析配置
        
    Example:
        >>> analyzer = ReadingPreferenceAnalyzer()
        >>> result = analyzer.analyze(student_id="2021001")
    """
    
    def analyze(self, student_id: str) -> AnalysisResult:
        """分析学生阅读偏好
        
        Args:
            student_id: 学号
            
        Returns:
            AnalysisResult: 分析结果对象
            
        Raises:
            StudentNotFoundError: 学生不存在时抛出
        """
        pass
```

#### 4.1.4 异常处理
使用自定义异常类：
```python
# core/exceptions.py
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
```

### 4.2 前端代码规范

#### 4.2.1 Vue组件规范
```vue
<template>
  <div class="reading-chart">
    <!-- 组件内容 -->
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import type { PropType } from 'vue'

// Props定义
const props = defineProps({
  data: {
    type: Array as PropType<any[]>,
    required: true,
    default: () => []
  },
  title: {
    type: String,
    default: ''
  }
})

//  emits定义
const emit = defineEmits<{
  (e: 'update', value: any): void
}>()

// 响应式数据
const chartInstance = ref<any>(null)

// 计算属性
const processedData = computed(() => {
  return props.data.map(item => ({
    ...item,
    value: item.value * 100
  }))
})

// 生命周期
onMounted(() => {
  initChart()
})

// 方法
const initChart = () => {
  // 初始化图表
}
</script>

<style scoped>
.reading-chart {
  width: 100%;
  height: 400px;
}
</style>
```

#### 4.2.2 组件命名规范
- 组件文件使用 PascalCase：`ReadingChart.vue`, `StudentCard.vue`
- 组件名由至少两个单词组成
- 基础组件以 `Base` 开头：`BaseButton.vue`, `BaseInput.vue`
- 业务组件体现功能：`StudentAnalysis.vue`, `BookRecommendation.vue`

#### 4.2.3 代码风格
- 使用 ESLint + Prettier
- 使用 TypeScript 进行类型检查
- 使用 Composition API（`<script setup>`）

### 4.3 数据库规范

#### 4.3.1 命名规范
- 表名使用小写复数：`students`, `books`, `borrow_records`
- 字段名使用小写蛇形：`student_id`, `borrow_date`
- 主键统一使用 `id`
- 外键使用 `关联表名_id`：`student_id`, `book_id`
- 索引使用 `idx_表名_字段名`：`idx_students_college`
- 唯一约束使用 `uk_表名_字段名`：`uk_students_id`

#### 4.3.2 表设计规范
```sql
-- 必须包含的字段
CREATE TABLE students (
    id VARCHAR(20) PRIMARY KEY COMMENT '学号',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    is_active BOOLEAN DEFAULT TRUE COMMENT '是否有效',
    
    -- 业务字段
    name VARCHAR(50) NOT NULL COMMENT '姓名',
    gender ENUM('男', '女') COMMENT '性别',
    college VARCHAR(100) COMMENT '学院',
    major VARCHAR(100) COMMENT '专业',
    class VARCHAR(50) COMMENT '班级',
    enrollment_year INT COMMENT '入学年份',
    
    -- 索引
    INDEX idx_students_college (college),
    INDEX idx_students_major (major),
    INDEX idx_students_enrollment (enrollment_year)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='学生信息表';
```

#### 4.3.3 SQLAlchemy模型规范
```python
# models/base.py
from datetime import datetime
from sqlalchemy import Column, DateTime, Boolean
from sqlalchemy.ext.declarative import declared_attr

class BaseModel:
    """基础模型类"""
    
    id = Column(String(20), primary_key=True, comment="主键ID")
    created_at = Column(DateTime, default=datetime.now, comment="创建时间")
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now, comment="更新时间")
    is_active = Column(Boolean, default=True, comment="是否有效")
    
    @declared_attr
    def __tablename__(cls):
        """自动生成表名（复数形式）"""
        return cls.__name__.lower() + 's'

# models/student.py
from sqlalchemy import Column, String, Enum
from sqlalchemy.orm import relationship
from .base import BaseModel

class Student(BaseModel):
    """学生模型"""
    
    name = Column(String(50), nullable=False, comment="姓名")
    gender = Column(Enum('男', '女'), comment="性别")
    college = Column(String(100), comment="学院")
    major = Column(String(100), comment="专业")
    class_ = Column('class', String(50), comment="班级")
    enrollment_year = Column(Integer, comment="入学年份")
    
    # 关系定义
    borrow_records = relationship("BorrowRecord", back_populates="student")
    
    def __repr__(self):
        return f"<Student(id={self.id}, name={self.name})>"
```

## 5. API设计规范

### 5.1 RESTful API规范

#### 5.1.1 路径命名
- 使用名词复数：`/api/students`, `/api/books`
- 资源嵌套表示从属关系：`/api/students/{id}/records`
- 动作使用HTTP方法表示，不用动词：`POST /api/records` 而不是 `POST /api/createRecord`

#### 5.1.2 响应格式
```json
{
  "code": 200,
  "message": "success",
  "data": {
    "items": [],
    "total": 100,
    "page": 1,
    "size": 20
  },
  "timestamp": "2024-01-01T12:00:00Z"
}
```

#### 5.1.3 错误响应
```json
{
  "code": 40001,
  "message": "参数验证失败",
  "errors": [
    {
      "field": "student_id",
      "message": "学号不能为空"
    }
  ],
  "timestamp": "2024-01-01T12:00:00Z"
}
```

#### 5.1.4 状态码使用
- `200`：成功
- `201`：创建成功
- `204`：删除成功（无返回内容）
- `400`：请求参数错误
- `401`：未授权
- `403`：禁止访问
- `404`：资源不存在
- `422`：数据验证错误
- `500`：服务器内部错误

### 5.2 API文档规范
使用 OpenAPI 3.0 标准，通过 FastAPI 自动生成：
```python
from fastapi import APIRouter, Depends, HTTPException
from typing import List

router = APIRouter(prefix="/api/students", tags=["学生管理"])

@router.get("", response_model=List[StudentResponse])
async def get_students(
    college: Optional[str] = None,
    major: Optional[str] = None,
    skip: int = 0,
    limit: int = 100
):
    """获取学生列表
    
    - **college**: 学院筛选
    - **major**: 专业筛选
    - **skip**: 跳过记录数
    - **limit**: 返回记录数
    """
    pass

@router.get("/{student_id}", response_model=StudentResponse)
async def get_student(student_id: str):
    """获取单个学生详情
    
    - **student_id**: 学号
    """
    pass
```

## 6. 测试规范

### 6.1 测试类型
- **单元测试**：测试单个函数或方法
- **集成测试**：测试模块间接口
- **API测试**：测试HTTP接口
- **性能测试**：测试系统性能指标

### 6.2 测试覆盖率要求
- 总体覆盖率 ≥ 80%
- 核心业务逻辑覆盖率 ≥ 90%
- API接口测试覆盖率 100%

### 6.3 测试代码规范
```python
# tests/test_services/test_analysis_service.py
import pytest
from app.services.analysis_service import ReadingPreferenceAnalyzer

class TestReadingPreferenceAnalyzer:
    """阅读偏好分析器测试"""
    
    @pytest.fixture
    def analyzer(self):
        """测试夹具"""
        return ReadingPreferenceAnalyzer()
    
    def test_analyze_student_success(self, analyzer):
        """测试学生分析成功"""
        # Arrange
        student_id = "2021001"
        
        # Act
        result = analyzer.analyze(student_id)
        
        # Assert
        assert result is not None
        assert result.student_id == student_id
        assert len(result.preferences) > 0
    
    def test_analyze_nonexistent_student(self, analyzer):
        """测试分析不存在的学生"""
        # Arrange
        student_id = "NONEXISTENT"
        
        # Act & Assert
        with pytest.raises(StudentNotFoundError):
            analyzer.analyze(student_id)
```

## 7. Git提交规范

### 7.1 Commit Message格式
```
type(scope): subject

body

footer
```

### 7.2 Type类型
- `feat`: 新功能
- `fix`: 修复bug
- `docs`: 文档更新
- `style`: 代码格式调整（不影响代码运行）
- `refactor`: 代码重构（既不是新功能也不是bug修复）
- `test`: 测试相关
- `chore`: 构建过程或辅助工具变动

### 7.3 Scope范围
- `api`: API相关
- `service`: 业务逻辑相关
- `model`: 数据模型相关
- `ui`: 前端界面相关
- `db`: 数据库相关
- `config`: 配置相关
- `deps`: 依赖管理

### 7.4 示例
```bash
# 新功能
git commit -m "feat(api): 添加学生阅读偏好分析接口"

# 修复bug
git commit -m "fix(service): 修复推荐算法计算错误"

# 文档更新
git commit -m "docs: 更新API文档说明"

# 重构
git commit -m "refactor(service): 重构数据分析模块，提高性能"

# 带详细描述
git commit -m "feat(recommendation): 实现基于协同过滤的图书推荐

- 添加用户相似度计算
- 实现物品推荐算法
- 优化推荐结果排序

Closes #123"
```

## 8. 部署规范

### 8.1 Docker部署
```dockerfile
# Dockerfile.backend
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### 8.2 环境变量配置
```bash
# .env
# 应用配置
APP_NAME=library-analysis
APP_ENV=production
SECRET_KEY=your-secret-key-here
DEBUG=False

# 数据库配置
DATABASE_URL=postgresql://user:password@localhost:5432/library_analysis
REDIS_URL=redis://localhost:6379/0

# 外部服务
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# 分析配置
RECOMMENDATION_TOP_N=10
ANALYSIS_CACHE_TTL=3600
```

### 8.3 Nginx配置
```nginx
server {
    listen 80;
    server_name your-domain.com;
    
    location / {
        proxy_pass http://localhost:3000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
    
    location /api {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

## 9. 监控与日志规范

### 9.1 日志级别
- `DEBUG`: 调试信息
- `INFO`: 一般信息
- `WARNING`: 警告信息
- `ERROR`: 错误信息
- `CRITICAL`: 严重错误

### 9.2 日志格式
```python
{
  "timestamp": "2024-01-01T12:00:00Z",
  "level": "INFO",
  "logger": "app.services.analysis",
  "message": "学生阅读偏好分析完成",
  "context": {
    "student_id": "2021001",
    "duration": "1.23s"
  }
}
```

### 9.3 监控指标
- API响应时间
- 数据库查询性能
- 分析任务执行时间
- 系统资源使用率
- 错误率和异常统计

## 10. 安全规范

### 10.1 认证授权
- 使用JWT进行身份认证
- API接口需要权限验证
- 敏感操作需要二次确认
- 密码加密存储（bcrypt）

### 10.2 数据安全
- 学生敏感信息脱敏处理
- 数据库连接使用连接池
- SQL注入防护（使用ORM）
- 文件上传类型和大小限制

### 10.3 API安全
- 启用CORS限制
- 设置请求频率限制
- 使用HTTPS传输
- 敏感数据加密存储

## 11. 性能优化规范

### 11.1 数据库优化
- 合理使用索引
- 避免N+1查询
- 使用连接池
- 定期分析和优化表

### 11.2 缓存策略
- 热点数据使用Redis缓存
- 分析结果缓存（TTL: 1小时）
- 静态资源CDN加速
- 数据库查询结果缓存

### 11.3 代码优化
- 使用异步处理耗时任务
- 批量操作代替循环单条操作
- 算法复杂度优化
- 内存泄漏检测

## 12. 验收标准

### 12.1 功能验收
- [ ] 数据导入功能正常，支持Excel/CSV格式
- [ ] 个人阅读画像准确生成
- [ ] 群体分析支持多维度筛选
- [ ] 推荐算法准确率>70%
- [ ] 可视化图表展示正常
- [ ] 报告导出功能可用

### 12.2 性能验收
- [ ] API平均响应时间<200ms
- [ ] 数据分析任务执行时间<5秒
- [ ] 支持并发用户数≥50
- [ ] 页面加载时间<3秒

### 12.3 安全验收
- [ ] 通过安全扫描，无高危漏洞
- [ ] 用户认证授权正常工作
- [ ] 敏感数据加密存储
- [ ] API接口有权限控制

### 12.4 文档验收
- [ ] API文档完整准确
- [ ] 用户操作手册齐全
- [ ] 部署文档清晰明了
- [ ] 代码注释完整

## 13. 维护规范

### 13.1 代码审查
- 所有代码必须经过审查才能合并
- 审查重点：功能正确性、性能、安全性、可读性
- 使用GitHub Pull Request流程

### 13.2 版本管理
- 使用语义化版本：`MAJOR.MINOR.PATCH`
- 主分支：`main`（生产环境）
- 开发分支：`develop`（开发环境）
- 功能分支：`feature/xxx`
- 修复分支：`hotfix/xxx`

### 13.3 备份策略
- 数据库每日自动备份
- 备份文件保留30天
- 定期测试备份恢复
- 关键配置文件版本控制

---

**文档版本**: v1.0  
**最后更新**: 2024-01-01  
**维护人员**: 开发团队