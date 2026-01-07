# Authentication 模块

## 📋 模块概述

用户认证模块，负责用户注册、登录、JWT令牌管理和用户资料管理。

---

## 🎯 核心功能

1. **用户注册** - 新用户账户创建和验证
2. **用户登录** - JWT认证和令牌颁发
3. **令牌刷新** - Access token 自动刷新机制
4. **用户资料** - 个人信息查询和更新
5. **权限管理** - 用户类型和状态管理

---

## 📊 数据模型

### User 模型

**数据库表：** `users`

**核心字段：**
- `username` - 用户名（唯一）
- `email` - 邮箱地址（唯一）
- `phone` - 手机号码
- `nickname` - 用户昵称
- `avatar` - 头像图片
- `user_type` - 用户类型（user/admin）
- `status` - 账户状态（0=正常/1=禁用）

**详细定义：** 参考 [docs/database/DATABASE.md](../../docs/database/DATABASE.md#user)

---

## 🔌 API接口

| 方法 | 路径 | 功能 | 认证 |
|------|------|------|------|
| POST | `/api/auth/register/` | 用户注册 | ❌ |
| POST | `/api/auth/login/` | 用户登录 | ❌ |
| POST | `/api/auth/token/refresh/` | 刷新令牌 | ❌ |
| GET | `/api/auth/user/` | 获取用户信息 | ✓ |
| PUT | `/api/auth/user/` | 更新用户信息 | ✓ |
| PATCH | `/api/auth/user/` | 部分更新用户信息 | ✓ |

**详细文档：** 参考 [docs/api/API_REFERENCE.md](../../docs/api/API_REFERENCE.md#认证模块)

---

## 🏗️ 架构设计

```
authentication/
├── models.py          # 用户模型定义
├── serializers.py     # 数据序列化
├── views.py           # API视图
├── urls.py            # 路由配置
├── admin.py           # 后台管理
└── migrations/        # 数据库迁移
```

---

## 💻 使用示例

### 1. 用户注册

```python
from django.contrib.auth import get_user_model

User = get_user_model()

# 创建用户
user = User.objects.create_user(
    username='testuser',
    email='test@example.com',
    password='secure_password'
)

# 设置额外字段
user.nickname = '测试用户'
user.phone = '13800138000'
user.save()
```

### 2. 用户验证

```python
from django.contrib.auth import authenticate

# 验证用户凭据
user = authenticate(username='testuser', password='secure_password')
if user:
    print(f"验证成功: {user.username}")
else:
    print("用户名或密码错误")
```

### 3. JWT令牌生成

```python
from rest_framework_simplejwt.tokens import RefreshToken

# 生成令牌
refresh = RefreshToken.for_user(user)
access_token = str(refresh.access_token)
refresh_token = str(refresh)

print(f"Access Token: {access_token}")
print(f"Refresh Token: {refresh_token}")
```

### 4. 权限检查

```python
# 检查是否为管理员
if user.is_admin():
    print("管理员用户")

# 检查账户是否激活
if user.is_account_active():
    print("账户正常")
```

---

## 🔒 安全机制

### 1. 密码加密

使用 Django 内置的 PBKDF2 算法加密密码：

```python
from django.contrib.auth.hashers import make_password, check_password

# 加密密码
hashed = make_password('my_password')

# 验证密码
is_valid = check_password('my_password', hashed)
```

### 2. JWT配置

配置文件：`config/settings.py`

```python
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(hours=1),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),
    'ROTATE_REFRESH_TOKENS': False,
    'BLACKLIST_AFTER_ROTATION': True,
    'ALGORITHM': 'HS256',
    'SIGNING_KEY': SECRET_KEY,
}
```

### 3. 权限类

```python
from rest_framework.permissions import IsAuthenticated
from core.permissions import IsAdmin

class UserViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]  # 需要登录
    
class AdminViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAdmin]  # 需要管理员权限
```

---

## 🧪 测试用例

### 单元测试示例

```python
from django.test import TestCase
from django.contrib.auth import get_user_model

User = get_user_model()

class UserModelTest(TestCase):
    
    def test_create_user(self):
        """测试创建用户"""
        user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.assertEqual(user.username, 'testuser')
        self.assertTrue(user.check_password('testpass123'))
    
    def test_is_admin(self):
        """测试管理员检查"""
        user = User.objects.create_user(
            username='admin',
            user_type='admin'
        )
        self.assertTrue(user.is_admin())
```

---

## 📝 常见问题

### Q: 如何重置用户密码？

```python
user = User.objects.get(username='testuser')
user.set_password('new_password')
user.save()
```

### Q: 如何禁用用户账户？

```python
user = User.objects.get(username='testuser')
user.status = '1'  # 设置为禁用状态
user.save()
```

### Q: 如何验证 JWT 令牌？

```python
from rest_framework_simplejwt.tokens import AccessToken

try:
    token = AccessToken(token_string)
    user_id = token['user_id']
    print(f"令牌有效，用户ID: {user_id}")
except Exception as e:
    print(f"令牌无效: {e}")
```

---

## 🔗 相关文档

- [数据库文档](../../docs/database/DATABASE.md#user)
- [API接口文档](../../docs/api/API_REFERENCE.md#认证模块)
- [代码规范](../../.github/CODING_STANDARDS.md)
- [Agent约束规则](../../.agent.md)

---

## 📌 注意事项

1. ⚠️ 修改 User 模型前必须阅读 [DATABASE.md](../../docs/database/DATABASE.md)
2. ⚠️ 所有密码必须加密存储，禁止明文
3. ⚠️ JWT Secret Key 必须保密，不可泄露
4. ⚠️ 修改API接口必须更新 [API_REFERENCE.md](../../docs/api/API_REFERENCE.md)
5. ⚠️ 用户敏感信息（密码、token）不可记录到日志

---

**模块维护者：** 开发团队  
**最后更新：** 2026年1月7日
