# Git Hooks 与数据库文档版本化快速入门

## ✅ 已完成的配置

### 1. Git Hooks 系统 ✓
- ✅ Pre-commit hook 脚本：`.githooks/pre-commit`
- ✅ Windows 批处理版本：`.githooks/pre-commit.bat`
- ✅ 安装脚本：`backend/scripts/install_hooks.py`

### 2. 文档版本化系统 ✓
- ✅ 自动版本化功能已集成到文档生成脚本
- ✅ 支持基于 Migration 版本号的归档
- ✅ 支持 Git commit hash 关联
- ✅ 自动生成版本索引

---

## 🚀 快速开始

### 第一步：初始化 Git 仓库（如果还没有）

```bash
# 在项目根目录执行
cd c:\Users\XXK\Desktop\desktop\wk
git init
```

### 第二步：安装 Git Hooks

```bash
# 进入后端目录
cd backend

# 运行安装脚本
python scripts/install_hooks.py
```

**预期输出：**
```
============================================================
🔧 Git Hooks 安装工具
============================================================

📁 项目目录: C:\Users\XXK\Desktop\desktop\wk
✅ Git 已安装
✅ 当前在 Git 仓库中
✅ Hooks 目录存在
📝 配置 Git hooks 路径...
✅ Git hooks 路径已配置: .githooks
💻 Windows 系统 - 跳过执行权限设置
🔍 验证安装...
✅ Git hooks 配置验证成功: .githooks

============================================================
✅ Git Hooks 安装完成！
============================================================
```

### 第三步：测试文档版本化

```bash
# 生成文档（会自动创建第一个版本）
python scripts/generate_db_docs.py -m "初始版本"
```

**预期输出：**
```
============================================================
📚 数据库文档自动生成工具
📦 版本化: 已启用
============================================================

🔍 开始扫描数据库模型...
  📝 处理模型: authentication.User
  📝 处理模型: camera.CameraConfig
  📝 处理模型: camera.CameraDetectionSession
  📝 处理模型: detection.DetectionTask
  📝 处理模型: detection.VideoDetectionSegment
✅ 数据库文档已生成: C:\Users\XXK\Desktop\desktop\wk\docs\database\DATABASE.md
📦 文档已归档: C:\Users\XXK\Desktop\desktop\wk\docs\database\versions\v0001_xxx_yyy
✅ 变更日志已更新: C:\Users\XXK\Desktop\desktop\wk\docs\database\CHANGELOG.md

============================================================
✨ 文档生成完成！
📁 版本存储目录: C:\Users\XXK\Desktop\desktop\wk\docs\database\versions
============================================================
```

### 第四步：查看版本历史

```bash
python scripts/generate_db_docs.py --version
```

**预期输出：**
```
📚 数据库文档版本历史 (共 1 个版本):

版本号                          Migration    Git Hash   生成时间
--------------------------------------------------------------------------------
v0001_abc1234_20260107_173045  0001         abc1234    2026-01-07T17:30:45
```

---

## 📝 使用演示

### 场景1：修改数据库模型

```bash
# 1. 编辑模型文件
# 例如：在 backend/apps/authentication/models.py 添加字段

# 2. 创建 migration
python manage.py makemigrations

# 3. 应用 migration
python manage.py migrate

# 4. 生成文档（自动版本化）
python scripts/generate_db_docs.py -m "添加用户积分字段"

# 5. 提交代码
git add .
git commit -m "feat(auth): 添加用户积分字段"
```

**Pre-commit hook 会自动运行：**
```
🔍 检查数据库模型变更...
📝 检测到 models.py 文件变更:
   - backend/apps/authentication/models.py
✅ 检测到 1 个 migration 文件
✅ 数据库文档已更新
✅ Pre-commit 检查通过
```

### 场景2：忘记更新文档

```bash
# 1-3步骤同上，但忘记执行第4步
git add .
git commit -m "feat: 添加新字段"
```

**Hook 会提醒：**
```
🔍 检查数据库模型变更...
📝 检测到 models.py 文件变更:
   - backend/apps/authentication/models.py
⚠️  警告: 数据库模型已变更，但文档未更新!
   请执行: python scripts/generate_db_docs.py -m '变更说明'

是否自动生成文档? [Y/n]: y

📚 正在生成数据库文档...
✅ 文档已生成
✅ 文档已添加到暂存区
✅ Pre-commit 检查通过
```

---

## 📁 版本化目录结构

执行几次文档生成后，目录结构如下：

```
docs/database/
├── DATABASE.md                              # 当前最新版本
├── CHANGELOG.md                             # 变更日志
├── GIT_HOOKS_GUIDE.md                       # Git Hooks使用指南
└── versions/                                # 版本归档
    ├── INDEX.md                             # 版本索引
    ├── v0001_abc1234_20260107_100530/      # 第1版
    │   ├── DATABASE.md
    │   └── VERSION_INFO.txt
    ├── v0002_def5678_20260107_143022/      # 第2版
    │   ├── DATABASE.md
    │   └── VERSION_INFO.txt
    └── v0003_ghi9012_20260107_173045/      # 第3版
        ├── DATABASE.md
        └── VERSION_INFO.txt
```

---

## 🔍 验证安装

### 检查 Git Hooks 配置

```bash
git config core.hooksPath
# 应该输出: .githooks
```

### 手动测试 Hook

```bash
cd backend
python ../.githooks/pre-commit
```

### 检查版本目录

```bash
dir docs\database\versions
# 应该看到版本目录
```

---

## 📖 详细文档

- **[Git Hooks 使用指南](GIT_HOOKS_GUIDE.md)** - 完整的使用说明
- **[DATABASE.md](DATABASE.md)** - 当前数据库文档
- **[CHANGELOG.md](CHANGELOG.md)** - 变更历史
- **[versions/INDEX.md](versions/INDEX.md)** - 版本索引

---

## 🎯 核心优势

### 1. 自动化
- ✅ 提交时自动检测变更
- ✅ 自动提醒更新文档
- ✅ 可选自动生成文档

### 2. 版本化
- ✅ 每次生成自动归档
- ✅ 基于 Migration 版本管理
- ✅ 关联 Git commit
- ✅ 随时回溯历史

### 3. 可追溯
- ✅ 完整的变更历史
- ✅ 版本信息详细
- ✅ 支持版本对比

### 4. 强制规范
- ✅ 防止忘记更新文档
- ✅ 确保文档与代码同步
- ✅ 提高代码质量

---

## ⚠️ 注意事项

1. **首次使用前必须初始化 Git 仓库**
   ```bash
   git init
   ```

2. **确保 Python 环境正确**
   ```bash
   python --version  # 应该是 3.9+
   ```

3. **Django 配置必须正确**
   ```bash
   cd backend
   python manage.py check
   ```

4. **Windows 用户注意**
   - 使用 PowerShell 或 CMD
   - Hook 会自动使用 .bat 版本

---

## 🆘 遇到问题？

### Git Hooks 未触发
```bash
# 检查配置
git config core.hooksPath

# 重新安装
cd backend
python scripts/install_hooks.py
```

### 文档生成失败
```bash
# 检查 Django
python manage.py check

# 手动测试
python scripts/generate_db_docs.py -m "test"
```

### 找不到版本目录
```bash
# 确认生成时启用了版本化
python scripts/generate_db_docs.py -m "test"
# 不要使用 --no-archive 参数
```

---

**配置完成后，你将拥有一个自动化、版本化、可追溯的数据库文档管理系统！** 🎉
