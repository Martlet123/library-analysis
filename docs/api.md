# API 接口文档

## 认证接口

### 用户登录

**POST** `/api/auth/login`

用户登录并获取访问令牌。

#### 请求参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| username | string | 是 | 用户名 |
| password | string | 是 | 密码 |

#### 请求示例

```json
{
  "username": "admin",
  "password": "password123"
}
```

#### 响应示例

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer"
}
```

---

### 获取当前用户信息

**GET** `/api/auth/me`

获取当前认证用户的信息。

#### 请求头

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| Authorization | string | 是 | Bearer Token |

#### 响应示例

```json
{
  "id": "1",
  "username": "admin",
  "email": "admin@example.com",
  "role": "admin",
  "is_admin": true,
  "is_active": true
}
```

## 学生接口

### 获取学生列表

**GET** `/api/students`

获取学生列表，支持分页和筛选。

#### 查询参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| college | string | 否 | 学院筛选 |
| major | string | 否 | 专业筛选 |
| page | integer | 否 | 页码，默认1 |
| size | integer | 否 | 每页大小，默认20，最大100 |

#### 响应示例

```json
{
  "items": [
    {
      "id": "2021001",
      "name": "张三",
      "gender": "男",
      "college": "计算机学院",
      "major": "计算机科学与技术",
      "class_": "1班",
      "enrollment_year": 2021,
      "created_at": "2024-01-01T00:00:00",
      "updated_at": "2024-01-01T00:00:00",
      "is_active": true
    }
  ],
  "total": 100,
  "page": 1,
  "size": 20
}
```

### 获取学生详情

**GET** `/api/students/{student_id}`

获取单个学生详情。

#### 路径参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| student_id | string | 是 | 学号 |

#### 响应示例

```json
{
  "id": "2021001",
  "name": "张三",
  "gender": "男",
  "college": "计算机学院",
  "major": "计算机科学与技术",
  "class_": "1班",
  "enrollment_year": 2021,
  "created_at": "2024-01-01T00:00:00",
  "updated_at": "2024-01-01T00:00:00",
  "is_active": true
}
```

### 创建学生

**POST** `/api/students`

创建新学生记录。

#### 请求参数

```json
{
  "id": "2021011",
  "name": "李明",
  "gender": "男",
  "college": "计算机学院",
  "major": "软件工程",
  "class_": "3班",
  "enrollment_year": 2021
}
```

---

### 更新学生

**PUT** `/api/students/{student_id}`

更新学生信息。

#### 请求参数

```json
{
  "name": "张三(改名)",
  "college": "计算机学院"
}
```

---

### 删除学生

**DELETE** `/api/students/{student_id}`

删除学生（软删除）。

## 图书接口

### 获取图书列表

**GET** `/api/books`

获取图书列表，支持分页和筛选。

#### 查询参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| category | string | 否 | 分类筛选 |
| keyword | string | 否 | 关键词搜索 |
| page | integer | 否 | 页码，默认1 |
| size | integer | 否 | 每页大小，默认20，最大100 |

#### 响应示例

```json
{
  "items": [
    {
      "id": "BK001",
      "title": "Python编程从入门到实践",
      "author": "埃里克·马瑟斯",
      "publisher": "人民邮电出版社",
      "publish_year": 2022,
      "category": "工业技术",
      "subcategory": "计算机",
      "isbn": "9787115545381",
      "price": 89.00,
      "created_at": "2024-01-01T00:00:00",
      "updated_at": "2024-01-01T00:00:00",
      "is_active": true
    }
  ],
  "total": 50,
  "page": 1,
  "size": 20
}
```

### 获取热门图书

**GET** `/api/books/popular`

获取热门图书列表。

#### 查询参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| limit | integer | 否 | 返回数量，默认10，最大50 |

### 获取图书详情

**GET** `/api/books/{book_id}`

获取单个图书详情。

#### 路径参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| book_id | string | 是 | 图书ID |

### 创建图书

**POST** `/api/books`

创建新图书记录。

#### 请求参数

```json
{
  "id": "BK016",
  "title": "Flask Web开发",
  "author": "Miguel Grinberg",
  "publisher": "人民邮电出版社",
  "publish_year": 2023,
  "category": "工业技术",
  "subcategory": "计算机",
  "isbn": "9787115545382",
  "price": 99.00
}
```

---

### 更新图书

**PUT** `/api/books/{book_id}`

更新图书信息。

### 删除图书

**DELETE** `/api/books/{book_id}`

删除图书（软删除）。

## 借阅记录接口

### 获取借阅记录

**GET** `/api/records`

获取借阅记录列表，支持分页和筛选。

#### 查询参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| student_id | string | 否 | 学号筛选 |
| book_id | string | 否 | 图书ID筛选 |
| page | integer | 否 | 页码，默认1 |
| size | integer | 否 | 每页大小，默认20，最大100 |

#### 响应示例

```json
{
  "items": [
    {
      "id": 1,
      "student_id": "2021001",
      "book_id": "BK001",
      "borrow_date": "2024-01-15",
      "return_date": "2024-02-10",
      "due_date": "2024-02-15",
      "renew_count": 0,
      "status": "returned",
      "created_at": "2024-01-15T00:00:00",
      "updated_at": "2024-02-10T00:00:00",
      "is_active": true
    }
  ],
  "total": 100,
  "page": 1,
  "size": 20
}
```

### 创建借阅记录

**POST** `/api/records`

创建新借阅记录。

#### 请求参数

```json
{
  "student_id": "2021001",
  "book_id": "BK001",
  "borrow_date": "2024-06-01",
  "due_date": "2024-07-01",
  "renew_count": 0,
  "status": "active"
}
```

### 批量导入借阅记录

**POST** `/api/records/import`

批量导入借阅记录。

#### 查询参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| file_path | string | 是 | CSV/Excel文件路径 |

## 分析接口

### 获取学生阅读分析

**GET** `/api/analysis/student/{student_id}`

获取学生阅读分析报告。

#### 路径参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| student_id | string | 是 | 学号 |

#### 响应示例

```json
{
  "student_id": "2021001",
  "name": "张三",
  "total_borrows": 5,
  "active_borrows": 1,
  "category_preferences": [
    {
      "category": "工业技术",
      "count": 3,
      "percentage": 60.00
    },
    {
      "category": "文学",
      "count": 2,
      "percentage": 40.00
    }
  ],
  "trend_data": [
    {"date": "2024-01", "value": 2},
    {"date": "2024-03", "value": 2},
    {"date": "2024-05", "value": 1}
  ],
  "reading_score": 85.5,
  "favorite_authors": ["埃里克·马瑟斯", "兰德尔·E·布莱恩特"]
}
```

### 获取群体分析

**GET** `/api/analysis/group`

获取群体分析报告。

#### 查询参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| college | string | 否 | 学院筛选 |
| major | string | 否 | 专业筛选 |

### 获取推荐图书

**GET** `/api/analysis/recommend/{student_id}`

获取推荐图书列表。

#### 路径参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| student_id | string | 是 | 学号 |

#### 查询参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| top_n | integer | 否 | 推荐数量，默认10，最大50 |

## 报告接口

### 生成学生阅读报告

**GET** `/api/reports/student/{student_id}`

生成学生阅读报告。

#### 路径参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| student_id | string | 是 | 学号 |

#### 查询参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| format | string | 否 | 报告格式，默认json |

### 生成群体报告

**GET** `/api/reports/group/{college}`

生成群体报告。

#### 路径参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| college | string | 是 | 学院 |

## 管理接口

### 获取系统统计信息

**GET** `/api/admin/stats`

获取系统统计信息（仅管理员）。

#### 响应示例

```json
{
  "total_students": 1000,
  "total_books": 5000,
  "total_records": 10000,
  "active_borrows": 500
}
```

### 获取系统日志

**GET** `/api/admin/logs`

获取系统日志（仅管理员）。

#### 查询参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| level | string | 否 | 日志级别，默认INFO |
