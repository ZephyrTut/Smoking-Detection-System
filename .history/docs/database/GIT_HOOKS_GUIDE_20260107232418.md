# Git Hooks 与数据库文档版本化使用指南

**最后更新：** 2026年1月7日

---

## 📋 概述

本项目已配置 Git Hooks 自动检测数据库模型变更，并实现数据库文档的版本化管理。

### 核心功能

1. ✅ **Pre-commit Hook** - 提交前自动检测 models.py 变更
2. ✅ **文档版本化** - 每次生成文档自动归档历史版本
3. ✅ **Migration追踪** - 基于 migration 版本号管理文档版本
4. ✅ **Git集成** - 关联 Git commit hash 便于追溯

---

## 🚀 快速开始

### 1. 安装 Git Hooks

```bash
# 进入后端目录
cd backend

# 运行安装脚本
python scripts/install_hooks.py
```

**安装完成后，你将看到：**
```
✅ Git hooks 路径已配置: .githooks
✅ Git Hooks 安装完成！
```

### 2. 验证安装

```bash
# 查看 Git hooks 配置
git config core.hooksPath
# 输出: .githooks

# 测试 hook 是否工作
cd backend
python ../.githooks/pre-commit
```

---

## 📝 工作流程

### 标准开发流程

```bash
# 1. 修改数据库模型
vim backend/apps/authentication/models.py
# 例如：添加新字段 score = models.IntegerField(...)

# 2. 创建 migration
python manage.py makemigrations
# 输出: Migrations for 'authentication':
#   0002_user_score.py

# 3. 应用 migration
python manage.py migrate

# 4. 生成文档（自动版本化）
python scripts/generate_db_docs.py -m "添加用户积分字段"

# 5. 提交代码
git add .
git commit -m "feat(auth): 添加用户积分字段"
# Pre-commit hook 会自动运行检测
```

### Pre-commit Hook 自动检测

当你执行 `git commit` 时，hook 会自动：

1. **检测 models.py 变更**
   ```
   📝 检测到 models.py 文件变更:
      - backend/apps/authentication/models.py
   ```

2. **检查 migration 文件**
   ```
   ✅ 检测到 1 个 migration 文件
   ```

3. **检查文档是否更新**
   ```
   ⚠️  警告: 数据库模型已变更，但文档未更新!
   是否自动生成文档? [Y/n]:
   ```

4. **自动生成并添加文档**（如果选择 Y）
   ```
   📚 正在生成数据库文档...
   ✅ 文档已生成
   ✅ 文档已添加到暂存区
   ✅ Pre-commit 检查通过
   ```

---

## 📦 文档版本化

### 版本化目录结构

```
docs/database/
├── DATABASE.md                      # 当前最新版本
├── CHANGELOG.md                     # 变更日志
└── versions/                        # 版本归档目录
    ├── INDEX.md                     # 版本索引
    ├── v0001_abc1234_20260107_100530/
    │   ├── DATABASE.md              # 该版本的文档快照
    │   └── VERSION_INFO.txt         # 版本信息
    ├── v0002_def5678_20260107_143022/
    │   ├── DATABASE.md
    │   └── VERSION_INFO.txt
    └── v0003_ghi9012_20260107_173045/
        ├── DATABASE.md
        └── VERSION_INFO.txt
```

### 版本号格式

**格式：** `v{migration版本}_{git_hash}_{时间戳}`

**示例：**
- `v0001_abc1234_20260107_100530`
  - Migration版本：0001
  - Git Commit：abc1234
  - 生成时间：2026-01-07 10:05:30

### 查看版本历史

```bash
cd backend

# 查看所有版本
python scripts/generate_db_docs.py --version
```

**输出示例：**
```
📚 数据库文档版本历史 (共 3 个版本):

版本号                          Migration    Git Hash   生成时间
--------------------------------------------------------------------------------
v0003_ghi9012_20260107_173045  0003         ghi9012    2026-01-07T17:30:45
v0002_def5678_20260107_143022  0002         def5678    2026-01-07T14:30:22
v0001_abc1234_20260107_100530  0001         abc1234    2026-01-07T10:05:30
```

### 查看特定版本

```bash
# 进入版本目录
cd docs/database/versions/v0002_def5678_20260107_143022/

# 查看文档
cat DATABASE.md

# 查看版本信息
cat VERSION_INFO.txt
```

**VERSION_INFO.txt 内容：**
```
版本号: v0002_def5678_20260107_143022
Migration版本: 0002
Git Commit: def5678
文档哈希: a1b2c3d4
生成时间: 2026-01-07T14:30:22
```

---

## 🛠️ 高级用法

### 禁用自动归档

如果不想归档某次生成的文档：

```bash
python scripts/generate_db_docs.py -m "临时更新" --no-archive
```

### 手动归档

只归档不生成新文档（在已有文档基础上）：

```bash
python scripts/generate_db_docs.py --archive
```

### 对比两个版本

```bash
# 使用 diff 工具对比
diff docs/database/versions/v0001_*/DATABASE.md \
     docs/database/versions/v0002_*/DATABASE.md

# 或使用 git diff
git diff --no-index \
  docs/database/versions/v0001_abc1234_20260107_100530/DATABASE.md \
  docs/database/versions/v0002_def5678_20260107_143022/DATABASE.md
```

---

## 🔧 配置选项

### 禁用 Pre-commit Hook

临时禁用（单次提交）：
```bash
git commit --no-verify -m "跳过 hook 检查"
```

永久禁用：
```bash
git config --unset core.hooksPath
```

重新启用：
```bash
git config core.hooksPath .githooks
```

### 自定义 Hook 行为

编辑 `.githooks/pre-commit` 文件：

```python
# 修改这些变量来自定义行为
AUTO_GENERATE_DOCS = True   # 是否自动生成文档
AUTO_ADD_DOCS = True         # 是否自动添加文档到暂存区
STRICT_MODE = False          # 严格模式（强制要求文档更新）
```

---

## 📊 版本管理策略

### 何时创建新版本？

每次运行 `generate_db_docs.py` 都会自动创建新版本，建议：

✅ **应该归档的情况：**
- 添加或删除模型
- 添加或删除字段
- 修改字段类型或约束
- 添加索引或唯一约束
- 修改关系（ForeignKey、ManyToMany）

⚠️ **可以跳过归档的情况：**
- 仅修改 verbose_name 或 help_text
- 修改 docstring 注释
- 格式调整

### 版本清理

定期清理旧版本（可选）：

```bash
# 删除3个月前的版本
find docs/database/versions -name "v*" -type d -mtime +90 -exec rm -rf {} \;

# 或者只保留最近10个版本
cd docs/database/versions
ls -t | tail -n +11 | xargs rm -rf
```

### 版本索引维护

版本索引文件 `docs/database/versions/INDEX.md` 会自动更新，包含：
- 版本号
- Migration版本
- Git Commit
- 生成时间

---

## 🐛 故障排查

### Hook 未触发

**问题：** 提交时没有运行 pre-commit hook

**解决方案：**
```bash
# 1. 检查配置
git config core.hooksPath
# 应该输出: .githooks

# 2. 重新安装
cd backend
python scripts/install_hooks.py

# 3. 检查文件权限（Unix/Linux/Mac）
chmod +x ../.githooks/pre-commit
```

### Hook 执行失败

**问题：** Hook 运行时报错

**解决方案：**
```bash
# 1. 手动测试 hook
cd backend
python ../.githooks/pre-commit

# 2. 检查 Python 环境
python --version  # 确保 Python 3.9+

# 3. 检查 Django 配置
python manage.py check

# 4. 查看详细错误
git commit -m "test" 2>&1 | tee commit_error.log
```

### 文档生成失败

**问题：** 文档生成脚本报错

**解决方案：**
```bash
# 1. 检查 Django 环境
cd backend
python manage.py check

# 2. 手动生成文档
python scripts/generate_db_docs.py -m "test"

# 3. 检查依赖
pip install -r requirements.txt

# 4. 查看详细错误
python scripts/generate_db_docs.py -m "test" 2>&1 | tee doc_error.log
```

### Windows 权限问题

**问题：** Windows 上无法执行 Python 脚本

**解决方案：**
```powershell
# 使用 .bat 版本
git commit -m "test"
# Hook 会自动调用 pre-commit.bat

# 或手动执行
python .githooks\pre-commit
```

---

## 📚 相关文档

- [.agent.md](../.agent.md) - AI约束规则
- [数据库文档](DATABASE.md) - 当前数据库结构
- [变更日志](CHANGELOG.md) - 变更历史
- [代码规范](.github/CODING_STANDARDS.md) - 开发规范

---

## 💡 最佳实践

### 1. 提交前检查

```bash
# 始终在提交前检查状态
git status

# 确保 migration 文件已暂存
git add backend/apps/*/migrations/*.py

# 确保文档已更新
python scripts/generate_db_docs.py -m "变更说明"
git add docs/database/
```

### 2. 有意义的变更说明

```bash
# ❌ 不好的说明
python scripts/generate_db_docs.py -m "更新"

# ✅ 好的说明
python scripts/generate_db_docs.py -m "添加User模型的score字段，用于存储用户积分"
```

### 3. 及时同步文档

```bash
# 每次 migrate 后立即生成文档
python manage.py migrate && \
python scripts/generate_db_docs.py -m "应用migration: 0002_user_score"
```

### 4. 定期审查版本

```bash
# 每月审查一次版本历史
python scripts/generate_db_docs.py --version

# 清理不必要的旧版本
cd docs/database/versions
ls -lh  # 查看大小
```

---

## 🎯 总结

通过 Git Hooks 和版本化管理，你可以：

✅ **自动化** - 提交时自动检测和提醒  
✅ **可追溯** - 每个版本都有完整的历史记录  
✅ **可回溯** - 随时查看任意时间点的数据库结构  
✅ **规范化** - 强制执行文档同步规范  

**记住：代码和文档永远保持同步！**
