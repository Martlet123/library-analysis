# 部署文档

## 环境要求

### 服务器要求

- **操作系统**: Ubuntu 20.04+ / CentOS 8+
- **CPU**: 4核心及以上
- **内存**: 8GB及以上
- **磁盘**: 50GB及以上可用空间
- **网络**: 固定IP地址

### 软件要求

- **Docker**: 20.10+
- **Docker Compose**: 2.0+
- **Nginx**: 1.18+ (如不使用Docker版本)
- **PostgreSQL**: 14+
- **Redis**: 7.0+

## 部署流程

### 1. 服务器准备

```bash
# 更新系统
sudo apt update && sudo apt upgrade -y

# 安装Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# 安装Docker Compose
sudo apt install docker-compose-plugin -y

# 添加当前用户到docker组
sudo usermod -aG docker $USER
```

### 2. 克隆项目

```bash
cd /opt
git clone <repository-url> demo1
cd demo1
```

### 3. 配置环境变量

```bash
# 复制环境变量文件
cp .env.example .env

# 编辑生产环境配置
nano .env
```

### 4. 构建Docker镜像

```bash
# 构建所有服务
docker-compose build

# 验证构建
docker-compose config
```

### 5. 启动服务

```bash
# 后台启动所有服务
docker-compose up -d

# 查看服务状态
docker-compose ps

# 查看日志
docker-compose logs -f
```

### 6. 配置域名

```bash
# 编辑Nginx配置
nano docker/nginx.conf
```

```nginx
server {
    listen 80;
    server_name your-domain.com;
    
    location / {
        proxy_pass http://frontend:3000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /api {
        proxy_pass http://backend:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

### 7. 配置SSL证书

```bash
# 安装Certbot
sudo apt install certbot python3-certbot-nginx -y

# 获取SSL证书
sudo certbot --nginx -d your-domain.com
```

## 数据库管理

### 初始化数据库

```bash
# 进入数据库容器
docker exec -it library-analysis-db psql -U user -d library_analysis

# 创建表
docker-compose exec backend python -m app.scripts.init_db
```

### 备份数据库

```bash
# 备份数据库
docker exec library-analysis-db pg_dump -U user library_analysis > backup.sql

# 恢复数据库
docker exec -i library-analysis-db psql -U user library_analysis < backup.sql
```

### 定期备份

```bash
# 添加cron任务
crontab -e

# 每天凌晨2点备份
0 2 * * * docker exec library-analysis-db pg_dump -U user library_analysis > /opt/demo1/backups/backup_$(date +\%Y\%m\%d).sql
```

## 监控与日志

### 查看服务状态

```bash
# 查看所有服务状态
docker-compose ps

# 查看特定服务日志
docker-compose logs backend
```

### 日志收集

```bash
# 查看所有日志
docker-compose logs -f

# 查看最近100行日志
docker-compose logs --tail=100 backend
```

### 性能监控

```bash
# 查看资源使用
docker stats

# 查看容器详细信息
docker inspect library-analysis-backend
```

## 维护操作

### 更新应用

```bash
# 拉取最新代码
git pull

# 重建并重启服务
docker-compose up -d --build

# 运行数据库迁移
docker-compose exec backend alembic upgrade head
```

### 重启服务

```bash
# 重启所有服务
docker-compose restart

# 重启特定服务
docker-compose restart backend
```

### 停止服务

```bash
# 停止所有服务
docker-compose down

# 停止并删除数据卷
docker-compose down -v
```

### 扩容

```bash
# 扩展后端服务到3个实例
docker-compose up -d --scale backend=3
```

## 故障排查

### 常见问题

1. **数据库连接失败**

```bash
# 检查数据库状态
docker-compose ps db

# 检查数据库日志
docker-compose logs db
```

2. **服务启动失败**

```bash
# 查看详细错误
docker-compose logs backend

# 检查端口占用
netstat -tlnp | grep 8000
```

3. **内存不足**

```bash
# 查看资源使用
docker stats

# 限制容器资源
# 编辑docker-compose.yml添加mem_limit
```

## 安全加固

### 防火墙配置

```bash
# 允许HTTP/HTTPS
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp

# 启用防火墙
sudo ufw enable
```

### 密钥管理

```bash
# 生成强随机密钥
openssl rand -base64 32 > .secret_key

# 确保密钥文件不在版本控制中
echo ".secret_key" >> .gitignore
```

### 定期更新

```bash
# 更新Docker镜像
docker-compose pull
docker-compose up -d --build
```
