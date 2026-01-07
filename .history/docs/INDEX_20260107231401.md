# 📖 文档快速索引

**吸烟识别系统 - 完整文档导航**

---

## 🚀 快速开始

| 文档 | 说明 | 适用人群 |
|------|------|---------|
| [README.md](../README.md) | 项目概述、快速安装、技术栈 | 所有人 |
| [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md) | AI约束与规范实施总结 | 开发者、AI助手 |

---

## 🤖 AI 助手必读

| 优先级 | 文档 | 说明 |
|--------|------|------|
| ⭐⭐⭐ | [.agent.md](../.agent.md) | **AI约束规则 - 最高优先级** |
| ⭐⭐⭐ | [docs/database/DATABASE.md](database/DATABASE.md) | 数据库表结构（数据库操作前必读） |
| ⭐⭐⭐ | [docs/api/API_REFERENCE.md](api/API_REFERENCE.md) | API接口文档（API开发前必读） |
| ⭐⭐ | [.github/IDENTITY.md](../.github/IDENTITY.md) | AI助手身份与职责定义 |
| ⭐⭐ | [.github/CODING_STANDARDS.md](../.github/CODING_STANDARDS.md) | 代码开发规范 |

**关键规则：**
> 任何数据库操作前必读 DATABASE.md  
> 任何API开发前必读 API_REFERENCE.md  
> 所有开发工作必须遵守 .agent.md 中的约束

---

## 📋 项目管理文档

| 文档 | 说明 |
|------|------|
| [TASK_PLAN.md](../TASK_PLAN.md) | 项目任务规划、进度跟踪 |
| [文档.md](../文档.md) | 系统需求与设计文档 |

---

## 🗄️ 数据库文档

| 文档 | 说明 | 自动生成 |
|------|------|----------|
| [DATABASE.md](database/DATABASE.md) | 所有表结构、字段说明 | ✓ |
| [CHANGELOG.md](database/CHANGELOG.md) | 数据库变更历史 | ✓ |

**生成命令：**
```bash
cd backend
python scripts/generate_db_docs.py -m "变更说明"
```

---

## 🔌 API 文档

| 文档 | 说明 | 类型 |
|------|------|------|
| [API_REFERENCE.md](api/API_REFERENCE.md) | 完整API接口文档 | 手动维护 |
| http://localhost:8000/api/docs/ | Swagger UI | 自动生成 |
| http://localhost:8000/api/redoc/ | ReDoc | 自动生成 |

---

## 📦 模块文档

### 后端模块

| 模块 | 文档 | 功能说明 |
|------|------|---------|
| Authentication | [README.md](../backend/apps/authentication/README.md) | 用户认证、JWT令牌管理 |
| Detection | [README.md](../backend/apps/detection/README.md) | 图片/视频检测、YOLOv8集成 |
| Camera | [README.md](../backend/apps/camera/README.md) | 摄像头管理、实时检测 |
| Analytics | [README.md](../backend/apps/analytics/README.md) | 数据统计分析（规划中） |

每个模块README包含：
- 📋 模块概述和核心功能
- 📊 数据模型详细说明  
- 🔌 API接口列表
- 💻 代码使用示例
- 📝 常见问题解答

---

## 📐 开发规范

| 章节 | 内容 |
|------|------|
| 第1章 | 代码风格规范（Python/JavaScript） |
| 第2章 | Git提交规范 |
| 第3章 | 分支管理策略 |
| 第4章 | API设计规范 |
| 第5章 | 数据库设计规范 |
| 第6章 | 错误处理规范 |
| 第7章 | 测试规范 |
| 第8章 | 文档规范 |
| 第9章 | 安全规范 |
| 第10章 | 性能优化 |
| 第11章 | **数据库开发规范** ⭐ |
| 第12章 | **API开发规范** ⭐ |
| 第13章 | **服务层开发规范** ⭐ |
| 第14章 | **日志记录规范** ⭐ |

📖 查看完整文档：[CODING_STANDARDS.md](../.github/CODING_STANDARDS.md)

---

## 🔧 工具与脚本

| 脚本 | 功能 | 命令 |
|------|------|------|
| generate_db_docs.py | 生成数据库文档 | `python scripts/generate_db_docs.py -m "说明"` |

---

## 📚 开发工作流

### 1️⃣ 开发前准备

```mermaid
graph LR
    A[收到开发任务] --> B{任务类型?}
    B -->|数据库相关| C[阅读 DATABASE.md]
    B -->|API相关| D[阅读 API_REFERENCE.md]
    B -->|模块功能| E[阅读模块 README]
    C --> F[开始开发]
    D --> F
    E --> F
```

**必读文档：**
- 数据库操作 → `docs/database/DATABASE.md`
- API开发 → `docs/api/API_REFERENCE.md`
- 模块开发 → `backend/apps/{module}/README.md`
- 代码规范 → `.github/CODING_STANDARDS.md`

### 2️⃣ 开发过程

**代码规范检查清单：**
- [ ] 模型字段包含 `verbose_name`
- [ ] 类和函数包含 docstring
- [ ] API视图添加 Swagger 注解
- [ ] 日志记录完整
- [ ] 异常处理完善
- [ ] 遵循命名规范

### 3️⃣ 开发后维护

**文档更新流程：**

```bash
# 1. 如果修改了数据库模型
python manage.py makemigrations
python manage.py migrate
python scripts/generate_db_docs.py -m "变更说明"

# 2. 如果修改了API
# - 确保添加了 Swagger 注解
# - 手动更新 docs/api/API_REFERENCE.md

# 3. 如果修改了模块功能
# - 更新对应的 backend/apps/{module}/README.md
```

---

## 🔍 快速查找

### 按开发场景查找文档

| 我想要... | 应该查看... |
|----------|-----------|
| 了解项目整体架构 | [README.md](../README.md) |
| 开始一个新任务 | [TASK_PLAN.md](../TASK_PLAN.md) |
| 添加/修改数据库字段 | [DATABASE.md](database/DATABASE.md) → [CODING_STANDARDS.md 第11章](../.github/CODING_STANDARDS.md) |
| 创建新的API接口 | [API_REFERENCE.md](api/API_REFERENCE.md) → [CODING_STANDARDS.md 第12章](../.github/CODING_STANDARDS.md) |
| 理解用户认证流程 | [authentication/README.md](../backend/apps/authentication/README.md) |
| 集成YOLOv8检测 | [detection/README.md](../backend/apps/detection/README.md) |
| 管理摄像头实时检测 | [camera/README.md](../backend/apps/camera/README.md) |
| 查看数据库变更历史 | [CHANGELOG.md](database/CHANGELOG.md) |
| 了解Git提交规范 | [CODING_STANDARDS.md 第2章](../.github/CODING_STANDARDS.md) |
| 了解AI助手约束规则 | [.agent.md](../.agent.md) |

### 按角色查找文档

#### 👨‍💻 开发者
1. [README.md](../README.md) - 快速上手
2. [CODING_STANDARDS.md](../.github/CODING_STANDARDS.md) - 代码规范
3. [DATABASE.md](database/DATABASE.md) - 数据库结构
4. [API_REFERENCE.md](api/API_REFERENCE.md) - API接口
5. 对应模块的 README.md - 模块详情

#### 🤖 AI助手
1. ⭐ [.agent.md](../.agent.md) - **必读约束规则**
2. [IDENTITY.md](../.github/IDENTITY.md) - 身份与职责
3. [DATABASE.md](database/DATABASE.md) - 数据库操作必读
4. [API_REFERENCE.md](api/API_REFERENCE.md) - API开发必读
5. [CODING_STANDARDS.md](../.github/CODING_STANDARDS.md) - 代码规范

#### 📋 项目管理者
1. [TASK_PLAN.md](../TASK_PLAN.md) - 任务规划
2. [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md) - 实施总结
3. [文档.md](../文档.md) - 需求设计

---

## 📊 文档统计

| 类型 | 数量 | 说明 |
|------|------|------|
| 核心文档 | 4 | README、TASK_PLAN、文档、IMPLEMENTATION_SUMMARY |
| AI约束文档 | 2 | .agent.md、IDENTITY.md |
| 规范文档 | 1 | CODING_STANDARDS.md |
| 数据库文档 | 2 | DATABASE.md、CHANGELOG.md |
| API文档 | 1 | API_REFERENCE.md |
| 模块文档 | 4 | 4个应用模块的README |
| 索引文档 | 1 | 本文档 |
| **总计** | **15** | 完整文档体系 |

---

## 🔗 外部资源

- [Django官方文档](https://docs.djangoproject.com/)
- [DRF官方文档](https://www.django-rest-framework.org/)
- [Vue 3官方文档](https://vuejs.org/)
- [YOLOv8文档](https://docs.ultralytics.com/)
- [Element Plus文档](https://element-plus.org/)

---

## 📌 重要提醒

> **对于AI助手：**  
> 在执行任何开发任务前，必须先阅读 [.agent.md](../.agent.md)  
> 数据库操作前必须阅读 [DATABASE.md](database/DATABASE.md)  
> API开发前必须阅读 [API_REFERENCE.md](api/API_REFERENCE.md)

> **对于开发者：**  
> 修改数据库后务必运行文档生成脚本  
> 创建API必须添加 Swagger 注解  
> 遵循代码规范，保持代码质量

---

**文档索引更新日期：** 2026年1月7日  
**维护者：** 开发团队
