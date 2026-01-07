# 🚭 吸烟识别系统

基于 YOLOv8 的智能吸烟行为检测系统，支持图片检测、视频检测和摄像头实时检测。

## 📋 项目简介

本系统采用深度学习技术，通过 YOLOv8 目标检测模型实现对吸烟行为的自动识别。系统提供 Web 界面，支持用户上传图片/视频进行检测，也支持实时摄像头监控检测。

### 主要功能

- 🔐 **用户认证**: 基于 JWT 的用户登录、注册与权限管理
- 🖼️ **图片检测**: 上传图片进行吸烟行为检测
- 🎬 **视频检测**: 上传视频文件进行逐帧检测分析
- 📹 **实时检测**: 摄像头实时监控，WebSocket 实时推送检测结果
- 📊 **统计分析**: 检测任务统计、数据可视化展示
- 👥 **用户管理**: 管理员对用户的增删改查操作
- 📷 **摄像头管理**: 摄像头设备配置与状态管理

## 🛠️ 技术栈

### 后端
- **框架**: Django 4.x + Django REST Framework
- **认证**: djangorestframework-simplejwt (JWT)
- **实时通信**: Django Channels + WebSocket
- **数据库**: MySQL 8.0+
- **缓存**: Redis 6.0+
- **AI 模型**: PyTorch + Ultralytics YOLOv8
- **图像处理**: OpenCV + Pillow

### 前端
- **框架**: Vue 3 + TypeScript
- **构建工具**: Vite
- **UI 组件**: Element Plus
- **状态管理**: Pinia
- **图表**: ECharts
- **HTTP 客户端**: Axios

## 📁 项目结构

```
wk/
├── backend/                    # 后端项目
│   ├── apps/                   # Django 应用
│   │   ├── authentication/     # 用户认证模块
│   │   ├── detection/          # 检测服务模块
│   │   ├── camera/             # 摄像头管理模块
│   │   └── analytics/          # 统计分析模块
│   ├── core/                   # 核心共享代码
│   ├── services/               # 业务服务层
│   ├── models/                 # AI 模型文件
│   ├── media/                  # 上传文件存储
│   ├── static/                 # 静态文件
│   ├── logs/                   # 日志文件
│   ├── requirements.txt        # Python 依赖
│   └── .env.example            # 环境变量模板
├── frontend/                   # 前端项目
│   └── src/                    # 源代码
├── docs/                       # 项目文档
├── .github/                    # GitHub 配置
│   ├── IDENTITY.md             # AI 助手身份说明
│   ├── CODING_STANDARDS.md     # 开发规范
│   └── workflows/              # CI/CD 配置
├── TASK_PLAN.md                # 任务规划文档
└── .gitignore                  # Git 忽略配置
```

## 🚀 快速开始

### 环境要求

- Python 3.9+
- Node.js 18+
- MySQL 8.0+
- Redis 6.0+
- CUDA 11.x (可选，GPU 加速)

### 后端安装

```bash
# 1. 进入后端目录
cd backend

# 2. 创建虚拟环境
python -m venv venv

# 3. 激活虚拟环境
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 4. 安装依赖
pip install -r requirements.txt

# 5. 复制环境变量配置
cp .env.example .env

# 6. 修改 .env 配置文件 (数据库密码等)

# 7. 创建数据库
mysql -u root -p
CREATE DATABASE smoke_detection CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
EXIT;

# 8. 执行数据库迁移
python manage.py migrate

# 9. 创建超级管理员
python manage.py createsuperuser

# 10. 启动开发服务器
python manage.py runserver
```

### 前端安装

```bash
# 1. 进入前端目录
cd frontend

# 2. 安装依赖
npm install

# 3. 启动开发服务器
npm run dev
```

### YOLOv8 模型

将训练好的 YOLOv8 模型文件 (`best.pt`) 放入 `backend/models/` 目录。

## 📖 API 文档

启动后端服务后，访问以下地址查看 API 文档：

- Swagger UI: `http://localhost:8000/swagger/`
- ReDoc: `http://localhost:8000/redoc/`

## 🔧 配置说明

### 环境变量

详细配置请参考 `backend/.env.example` 文件，主要配置项：

| 配置项 | 说明 | 默认值 |
|--------|------|--------|
| DEBUG | 调试模式 | True |
| DB_NAME | 数据库名 | smoke_detection |
| REDIS_URL | Redis 连接地址 | redis://localhost:6379/0 |
| YOLO_MODEL_PATH | 模型文件路径 | models/best.pt |
| YOLO_DEVICE | 推理设备 | cpu |

## 📊 模型性能

| 指标 | 数值 |
|------|------|
| 精确度 (Precision) | 93.8% |
| 召回率 (Recall) | 89.06% |
| mAP@0.5 | 93.8% |

## 🤝 开发指南

### 📚 项目文档索引

#### 核心文档
- 📋 [任务规划](TASK_PLAN.md) - 项目开发任务清单和进度跟踪
- 📐 [开发规范](.github/CODING_STANDARDS.md) - 代码风格、Git提交、API设计规范
- 🤖 [AI约束规则](.agent.md) - AI助手必须遵守的开发约束和文档引用规则
- 👤 [AI身份说明](.github/IDENTITY.md) - AI开发助手的职责和工作边界

#### 技术文档
- 🗄️ [数据库文档](docs/database/DATABASE.md) - 所有数据表结构、字段说明（中文注释）
- 📝 [数据库变更日志](docs/database/CHANGELOG.md) - 数据库结构变更历史记录
- � [数据库版本历史](docs/database/versions/INDEX.md) - 归档的所有版本快照
- 🔧 [Git Hooks使用指南](docs/database/GIT_HOOKS_GUIDE.md) - 自动检测与版本化管理
- �🔌 [API接口文档](docs/api/API_REFERENCE.md) - 所有API接口的详细说明和使用示例

#### 模块文档
- 🔐 [Authentication模块](backend/apps/authentication/README.md) - 用户认证、JWT令牌管理
- 🎯 [Detection模块](backend/apps/detection/README.md) - 图片/视频检测、YOLOv8集成
- 📹 [Camera模块](backend/apps/camera/README.md) - 摄像头管理、实时检测
- 📊 [Analytics模块](backend/apps/analytics/README.md) - 数据统计分析（规划中）

#### 在线API文档
- 📄 Swagger UI: [http://localhost:8000/api/docs/](http://localhost:8000/api/docs/)
- 📘 ReDoc: [http://localhost:8000/api/redoc/](http://localhost:8000/api/redoc/)

### 🔧 开发工具

#### Git Hooks自动检测（推荐）

**一键安装：**
```bash
cd backend
python scripts/install_hooks.py
```

安装后，每次 `git commit` 会自动：
- 🔍 检测 models.py 变更
- 📝 检查 migration 文件
- 📚 提醒更新文档
- 🤖 可选自动生成文档

**详细文档：** [Git Hooks使用指南](docs/database/GIT_HOOKS_GUIDE.md)

#### 数据库文档自动生成

```bash
# 生成/更新数据库文档（自动版本化归档）
cd backend
python scripts/generate_db_docs.py -m "变更说明"

# 查看所有版本历史
python scripts/generate_db_docs.py --version

# 禁用版本归档（临时）
python scripts/generate_db_docs.py -m "临时更新" --no-archive
```

**版本化管理：**
- ✅ 每次生成自动归档历史版本
- ✅ 基于 Migration 版本号管理
- ✅ 关联 Git commit hash
- ✅ 随时回溯任意版本

**版本存储目录：** `docs/database/versions/`

#### 代码质量检查
```bash
# Python代码检查
flake8 apps/ services/ core/

# 代码格式化
black apps/ services/ core/

# Django检查
python manage.py check
```

### 📖 开发流程

1. **开发前准备**
   - 阅读对应模块的 README 文档
   - 如涉及数据库操作，必读 [DATABASE.md](docs/database/DATABASE.md)
   - 如涉及API开发，必读 [API_REFERENCE.md](docs/api/API_REFERENCE.md)

2. **开发过程**
   - 遵循 [CODING_STANDARDS.md](.github/CODING_STANDARDS.md) 规范
   - 所有模型字段必须包含 `verbose_name` 和注释
   - 所有API视图必须添加 Swagger 文档注解
   - 使用统一的日志记录和错误处理

3. **开发后维护**
   - 数据库变更后运行文档生成脚本
   - 更新对应模块的 README 文档
   - Git提交遵循 Conventional Commits 规范

### ⚠️ 重要提醒

> **AI开发助手必读：** [.agent.md](.agent.md)  
> 任何数据库操作前必须阅读 [DATABASE.md](docs/database/DATABASE.md)  
> 任何API开发前必须阅读 [API_REFERENCE.md](docs/api/API_REFERENCE.md)

## 📄 许可证

MIT License

## 👥 贡献者

- AI 开发助手 (GitHub Copilot)
