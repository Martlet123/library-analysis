# 图书馆借阅记录学生阅读偏好分析系统

一个基于图书馆借阅数据的学生阅读偏好分析系统，提供数据导入、分析引擎、可视化展示和推荐功能。

## 目录

- [功能特性](#功能特性)
- [技术栈](#技术栈)
- [快速开始](#快速开始)
  - [环境要求](#环境要求)
  - [本地运行](#本地运行)
  - [Docker运行](#docker运行)
- [项目结构](#项目结构)
- [API文档](#api文档)
- [数据库设计](#数据库设计)
- [数据分析功能](#数据分析功能)
- [开发指南](#开发指南)
- [测试](#测试)
- [部署](#部署)
- [贡献](#贡献)
- [许可证](#许可证)

## 功能特性

- **数据导入**: 支持Excel/CSV批量导入学生、图书和借阅记录数据
- **个人阅读画像**: 分析学生借阅行为，生成个人阅读报告和偏好分析
- **群体分析**: 按学院、专业等维度进行群体阅读特征分析
- **智能推荐**: 基于内容的图书推荐算法
- **可视化展示**: 图表展示分析结果（前端模块）
- **趋势分析**: 借阅量趋势、热门图书排行等
- **权限管理**: 用户认证和角色权限控制

## 技术栈

### 后端
- Python 3.9+
- FastAPI - 高性能Web框架
- SQLAlchemy - ORM框架
- Pandas - 数据处理
- Scikit-learn - 机器学习
- PostgreSQL - 数据库
- Redis - 缓存

### 前端
- Vue.js 3
- Element Plus
- ECharts

### 基础设施
- Docker & Docker Compose
- Nginx

## 快速开始

### 环境要求

- Python 3.9+
- PostgreSQL 14+
- Redis 7.0+
- Node.js 18+ (前端开发)

### 本地运行

1. **克隆项目**

```bash
git clone <repository-url>
cd demo1
```

2. **配置环境变量**

```bash
cp .env.example .env
# 编辑.env文件，配置数据库连接等信息
```

3. **创建数据库**

```bash
createdb library_analysis
```

4. **安装依赖**

```bash
pip install -r requirements.txt
```

5. **初始化数据库**

```bash
python -m app.scripts.init_db
```

6. **启动后端服务**

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

7. **访问API文档**

打开浏览器访问 [http://localhost:8000/docs](http://localhost:8000/docs)

### Docker运行

1. **确保已安装Docker和Docker Compose**

2. **构建并启动服务**

```bash
docker-compose up --build
```

3. **访问服务**

- 前端: http://localhost:3000
- 后端API: http://localhost:8000
- API文档: http://localhost:8000/docs
- Nginx: http://localhost:80

## 项目结构

```
demo1/
├── app/                    # 后端应用
│   ├── api/               # API路由层
│   ├── core/              # 核心模块
│   ├── middleware/        # 中间件
│   ├── models/            # 数据模型
│   ├── schemas/           # Pydantic模型
│   ├── services/          # 业务逻辑层
│   └── utils/             # 工具函数
├── data/                  # 示例数据
├── docs/                  # 文档
├── frontend/              # 前端代码
├── scripts/               # 辅助脚本
├── tests/                 # 测试文件
├── docker/                # Docker配置
├── .env.example           # 环境变量示例
├── docker-compose.yml     # 容器编排配置
├── requirements.txt       # Python依赖
└── PROJECT_STANDARDS.md   # 项目规范
```

## API文档

### 认证接口

- `POST /api/auth/login` - 用户登录
- `GET /api/auth/me` - 获取当前用户信息

### 学生接口

- `GET /api/students` - 获取学生列表
- `GET /api/students/{student_id}` - 获取学生详情
- `POST /api/students` - 创建学生
- `PUT /api/students/{student_id}` - 更新学生
- `DELETE /api/students/{student_id}` - 删除学生

### 图书接口

- `GET /api/books` - 获取图书列表
- `GET /api/books/popular` - 获取热门图书
- `GET /api/books/{book_id}` - 获取图书详情
- `POST /api/books` - 创建图书
- `PUT /api/books/{book_id}` - 更新图书
- `DELETE /api/books/{book_id}` - 删除图书

### 借阅记录接口

- `GET /api/records` - 获取借阅记录
- `POST /api/records` - 创建借阅记录
- `POST /api/records/import` - 批量导入记录

### 分析接口

- `GET /api/analysis/student/{student_id}` - 获取学生阅读分析
- `GET /api/analysis/group` - 获取群体分析
- `GET /api/analysis/recommend/{student_id}` - 获取推荐图书

### 报告接口

- `GET /api/reports/student/{student_id}` - 生成学生阅读报告
- `GET /api/reports/group/{college}` - 生成群体报告

### 管理接口

- `GET /api/admin/stats` - 获取系统统计信息
- `GET /api/admin/logs` - 获取系统日志

完整API文档请访问: [http://localhost:8000/docs](http://localhost:8000/docs)

## 数据库设计

### 学生表 (students)

| 字段 | 类型 | 说明 |
|------|------|------|
| id | VARCHAR(20) | 学号(主键) |
| name | VARCHAR(50) | 姓名 |
| gender | ENUM | 性别 |
| college | VARCHAR(100) | 学院 |
| major | VARCHAR(100) | 专业 |
| class | VARCHAR(50) | 班级 |
| enrollment_year | INT | 入学年份 |
| created_at | TIMESTAMP | 创建时间 |
| updated_at | TIMESTAMP | 更新时间 |
| is_active | BOOLEAN | 是否有效 |

### 图书表 (books)

| 字段 | 类型 | 说明 |
|------|------|------|
| id | VARCHAR(20) | 图书ID(主键) |
| title | VARCHAR(200) | 书名 |
| author | VARCHAR(100) | 作者 |
| publisher | VARCHAR(100) | 出版社 |
| publish_year | INT | 出版年份 |
| category | VARCHAR(50) | 分类 |
| subcategory | VARCHAR(50) | 子分类 |
| isbn | VARCHAR(20) | ISBN |
| price | FLOAT | 价格 |
| created_at | TIMESTAMP | 创建时间 |
| updated_at | TIMESTAMP | 更新时间 |
| is_active | BOOLEAN | 是否有效 |

### 借阅记录表 (borrow_records)

| 字段 | 类型 | 说明 |
|------|------|------|
| id | INT | 记录ID(主键) |
| student_id | VARCHAR(20) | 学号(外键) |
| book_id | VARCHAR(20) | 图书ID(外键) |
| borrow_date | DATE | 借阅日期 |
| return_date | DATE | 归还日期 |
| due_date | DATE | 应还日期 |
| renew_count | INT | 续借次数 |
| status | VARCHAR(20) | 借阅状态 |
| created_at | TIMESTAMP | 创建时间 |
| updated_at | TIMESTAMP | 更新时间 |
| is_active | BOOLEAN | 是否有效 |

## 数据分析功能

### 个人阅读画像

- 总借阅次数统计
- 阅读偏好类别分析
- 趋势数据分析
- 阅读分数计算
- 常用作者统计

### 群体分析

- 学院/专业维度统计
- 生均借阅次数
- 分类分布分析
- 热门图书排行

### 推荐算法

- 基于内容的推荐
- 协同过滤推荐
- 个性化推荐排序

## 开发指南

### 编码规范

本项目遵循[项目规范文档](PROJECT_STANDARDS.md)中的编码规范：

- Python代码遵循PEP 8规范
- 使用Black进行代码格式化
- 使用Flake8进行代码检查
- 所有函数必须添加类型注解和文档字符串
- Git提交遵循语义化提交信息

### 开发环境配置

```bash
# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装开发依赖
pip install -r requirements.txt

# 安装pre-commit钩子(可选)
pip install pre-commit
pre-commit install
```

## 测试

### 运行测试

```bash
# 运行所有测试
pytest

# 运行特定测试
pytest tests/test_services/

# 查看测试覆盖率
pytest --cov=app --cov-report=html
```

### 测试覆盖

- 单元测试: 测试单个函数或方法
- 集成测试: 测试模块间接口
- API测试: 测试HTTP接口

## 部署

### Docker部署

```bash
# 构建并启动所有服务
docker-compose up -d

# 查看服务状态
docker-compose ps

# 停止服务
docker-compose down

# 重建服务
docker-compose up -d --build
```

### 生产环境部署

1. 配置环境变量 (`.env`)
2. 配置数据库连接
3. 配置Nginx反向代理
4. 配置SSL证书
5. 启动服务

详细部署步骤请参考[部署文档](docs/deployment.md)。

## 贡献

欢迎提交Issue和Pull Request来帮助改进项目！

1. Fork本项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启Pull Request

## 许可证

本项目采用MIT许可证。详见[LICENSE](LICENSE)文件。

## 联系方式

开发团队 - team@example.com

项目地址: [https://github.com/your-username/demo1](https://github.com/your-username/demo1)
