# 📐 项目开发规范

## 1. 代码风格规范

### Python (后端)
- **标准:** PEP8
- **工具:** black, flake8, isort
- **配置文件:** `.flake8`, `pyproject.toml`

```python
# ✅ 推荐写法
def get_user_by_id(user_id: int) -> Optional[User]:
    """根据用户ID获取用户信息."""
    try:
        return User.objects.get(id=user_id)
    except User.DoesNotExist:
        logger.warning(f"User with id {user_id} not found")
        return None

# ❌ 不推荐
def get_user(uid):
    u = User.objects.get(id=uid)
    return u
```

### JavaScript/TypeScript (前端)
- **标准:** ESLint + Prettier
- **工具:** eslint, prettier, husky
- **行长:** 100个字符

```typescript
// ✅ 推荐写法
interface UserProfile {
  id: number;
  username: string;
  email: string;
}

async function fetchUserProfile(userId: number): Promise<UserProfile> {
  const response = await axios.get(`/api/users/${userId}`);
  return response.data;
}

// ❌ 不推荐
async function getUser(id) {
  let user = await axios.get('/api/users/' + id)
  return user.data
}
```

---

## 2. Git提交规范

### Commit Message格式
```
<type>(<scope>): <subject>

<body>

<footer>
```

**Type类型:**
- `feat`: 新功能
- `fix`: 修复bug
- `docs`: 文档更新
- `style`: 代码格式调整 (不含逻辑变化)
- `refactor`: 代码重构
- `perf`: 性能优化
- `test`: 测试用例
- `chore`: 构建系统或依赖更新

**示例:**
```
feat(auth): implement JWT authentication

- Add SimpleJWT integration
- Create login and register endpoints
- Add token refresh mechanism

Closes #123
```

### 分支命名
- **主分支:** `main` (生产)
- **开发分支:** `develop` (集成)
- **特性分支:** `feature/task-name` (任务)
- **修复分支:** `fix/issue-name` (bug修复)
- **发布分支:** `release/v1.0.0` (版本发布)

**示例:**
```
feature/user-auth
feature/image-detection
fix/websocket-connection
```

---

## 3. 数据库设计规范

### 表命名
- 使用小写下划线分隔
- 名词复数或单数保持一致
- 添加前缀表示业务模块 (可选)

```sql
-- ✅ 推荐
users
detection_tasks
camera_configs
video_detection_segments

-- ❌ 不推荐
User
USERS_TABLE
user_info
```

### 字段命名
- 使用小写下划线分隔
- 避免缩写 (除非常用)
- 布尔字段使用 `is_` 前缀

```sql
-- ✅ 推荐
user_id
created_at
is_active
confidence_threshold

-- ❌ 不推荐
uid
created
active
conf_threshold
```

### 索引策略
- 主键: 自增int
- 外键: 加索引
- 频繁查询字段: 加索引
- 组合查询: 创建复合索引

```python
# Django ORM示例
class DetectionTask(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    task_name = models.CharField(max_length=255, db_index=True)
    status = models.CharField(max_length=20, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['user_id', 'status']),
            models.Index(fields=['created_at']),
        ]
```

---

## 4. REST API设计规范

### URL设计
```
GET    /api/v1/users              # 获取用户列表
GET    /api/v1/users/<id>         # 获取用户详情
POST   /api/v1/users              # 创建用户
PUT    /api/v1/users/<id>         # 更新用户全部字段
PATCH  /api/v1/users/<id>         # 更新用户部分字段
DELETE /api/v1/users/<id>         # 删除用户

# 关联资源
GET    /api/v1/users/<id>/tasks   # 获取用户的检测任务
```

### 响应格式
```json
// ✅ 成功响应
{
  "code": 200,
  "message": "Success",
  "data": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com"
  }
}

// ✅ 列表响应 (含分页)
{
  "code": 200,
  "message": "Success",
  "data": {
    "items": [...],
    "total": 100,
    "page": 1,
    "page_size": 10
  }
}

// ❌ 错误响应
{
  "code": 400,
  "message": "Invalid input",
  "errors": {
    "email": "Invalid email format"
  }
}
```

### HTTP状态码
- `200`: 请求成功
- `201`: 创建成功
- `204`: 删除成功 (无返回内容)
- `400`: 请求参数错误
- `401`: 未认证
- `403`: 无权限
- `404`: 资源不存在
- `500`: 服务器错误

---

## 5. 前端组件规范

### 组件结构
```vue
<template>
  <!-- 模板部分 -->
</template>

<script setup lang="ts">
// 导入
import { ref, computed } from 'vue'
import type { User } from '@/types'

// 类型定义
interface Props {
  userId: number
  showAvatar?: boolean
}

// 属性定义
const props = withDefaults(defineProps<Props>(), {
  showAvatar: true
})

// 响应式状态
const user = ref<User | null>(null)
const loading = ref(false)

// 计算属性
const displayName = computed(() => {
  return user.value?.nickname || user.value?.username || 'Unknown'
})

// 方法
async function fetchUser() {
  loading.value = true
  try {
    const response = await userApi.getUser(props.userId)
    user.value = response.data
  } catch (error) {
    console.error('Failed to fetch user:', error)
  } finally {
    loading.value = false
  }
}

// 生命周期
onMounted(() => {
  fetchUser()
})
</script>

<style scoped>
.container {
  padding: 16px;
}
</style>
```

### 命名约定
- 组件文件: PascalCase (UserProfile.vue)
- 组件名称: PascalCase
- Props: camelCase
- Event: kebab-case
- Slot: kebab-case

```vue
<template>
  <UserCard
    :user-id="userId"
    @update-profile="handleUpdateProfile"
  >
    <template #header>
      <h1>User Info</h1>
    </template>
  </UserCard>
</template>
```

---

## 6. 后端项目结构

```
project/
├── manage.py
├── requirements.txt
├── .env
├── .gitignore
├── config/                      # 项目配置
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   ├── wsgi.py
│   └── settings/
│       ├── base.py
│       ├── development.py
│       └── production.py
├── apps/
│   ├── auth/                    # 认证模块
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── serializers.py
│   │   ├── urls.py
│   │   └── tests.py
│   ├── detection/               # 检测模块
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── serializers.py
│   │   ├── consumers.py         # WebSocket
│   │   ├── services.py
│   │   ├── urls.py
│   │   └── tests.py
│   ├── camera/                  # 摄像头模块
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── serializers.py
│   │   ├── urls.py
│   │   └── tests.py
│   └── analytics/               # 统计模块
│       ├── models.py
│       ├── views.py
│       ├── serializers.py
│       ├── urls.py
│       └── tests.py
├── core/                        # 共享代码
│   ├── exceptions.py            # 自定义异常
│   ├── permissions.py           # 权限类
│   ├── pagination.py            # 分页类
│   ├── filters.py               # 过滤器
│   └── utils.py                 # 工具函数
├── services/                    # 业务服务
│   ├── detector.py              # YOLOv8检测服务
│   ├── file_handler.py          # 文件处理
│   └── notification.py          # 通知服务
├── tests/                       # 测试文件
├── docs/                        # 文档
└── media/                       # 用户上传文件
```

---

## 7. 前端项目结构

```
src/
├── main.ts                      # 入口文件
├── App.vue
├── api/                         # API请求
│   ├── auth.ts
│   ├── detection.ts
│   ├── camera.ts
│   └── analytics.ts
├── components/                  # 组件
│   ├── common/                  # 通用组件
│   │   ├── Loading.vue
│   │   ├── PageHeader.vue
│   │   └── Pagination.vue
│   ├── forms/                   # 表单组件
│   ├── charts/                  # 图表组件
│   └── layouts/                 # 布局组件
├── views/                       # 页面组件
│   ├── user/                    # 用户端
│   │   ├── LoginView.vue
│   │   ├── DetectionView.vue
│   │   └── ProfileView.vue
│   ├── admin/                   # 管理端
│   │   ├── UserManagement.vue
│   │   ├── TaskManagement.vue
│   │   └── Analytics.vue
├── router/
│   ├── index.ts                 # 路由配置
│   └── guards.ts                # 路由守卫
├── stores/                      # Pinia状态管理
│   ├── auth.ts
│   ├── detection.ts
│   ├── camera.ts
│   └── ui.ts
├── types/                       # TypeScript类型
│   ├── index.ts
│   ├── api.ts
│   └── models.ts
├── utils/                       # 工具函数
│   ├── http.ts                  # Axios配置
│   ├── storage.ts               # 本地存储
│   ├── formatter.ts             # 格式化
│   └── helpers.ts               # 辅助函数
├── styles/                      # 全局样式
│   ├── main.scss
│   ├── variables.scss           # 变量
│   └── common.scss              # 通用样式
└── assets/                      # 静态资源
    ├── images/
    ├── icons/
    └── fonts/
```

---

## 8. 注释规范

### Python文档字符串
```python
def detect_smoke(image_path: str, confidence_threshold: float = 0.5) -> List[Detection]:
    """
    检测图像中的吸烟行为.
    
    使用YOLOv8模型对输入图像进行推理,识别吸烟目标.
    
    Args:
        image_path: 输入图像路径
        confidence_threshold: 置信度阈值,默认0.5
    
    Returns:
        检测结果列表,包含边界框和置信度信息
    
    Raises:
        FileNotFoundError: 如果图像文件不存在
        ValueError: 如果阈值不在0-1之间
    
    Example:
        >>> results = detect_smoke('photo.jpg', 0.6)
        >>> for det in results:
        ...     print(det.confidence)
    """
    # 实现代码
```

### TypeScript JSDoc
```typescript
/**
 * 获取用户的检测任务列表
 * @param userId - 用户ID
 * @param options - 查询选项 (分页、排序等)
 * @returns 检测任务列表
 * @throws {AxiosError} 请求失败时抛出异常
 * 
 * @example
 * const tasks = await getUserTasks(1, { page: 1, pageSize: 10 })
 */
export async function getUserTasks(
  userId: number,
  options?: QueryOptions
): Promise<Task[]> {
  // 实现代码
}
```

---

## 9. 错误处理规范

### Python异常处理
```python
# ✅ 推荐: 捕获具体异常
try:
    user = User.objects.get(id=user_id)
except User.DoesNotExist:
    logger.warning(f"User not found: {user_id}")
    raise ValidationError("User does not exist")
except Exception as e:
    logger.error(f"Unexpected error: {str(e)}", exc_info=True)
    raise

# ❌ 不推荐: 捕获所有异常
try:
    user = User.objects.get(id=user_id)
except:
    pass
```

### TypeScript错误处理
```typescript
// ✅ 推荐
async function fetchUser(id: number) {
  try {
    const response = await api.get(`/users/${id}`)
    return response.data
  } catch (error) {
    if (axios.isAxiosError(error)) {
      throw new Error(error.response?.data?.message || 'Failed to fetch user')
    }
    throw error
  }
}

// ❌ 不推荐
async function fetchUser(id: number) {
  const response = await api.get(`/users/${id}`)
  return response.data
}
```

---

## 10. 测试规范

### Python单元测试
```python
from django.test import TestCase
from apps.auth.models import User

class UserModelTestCase(TestCase):
    def setUp(self):
        """测试前准备"""
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_user_creation(self):
        """测试用户创建"""
        self.assertEqual(self.user.username, 'testuser')
        self.assertTrue(self.user.check_password('testpass123'))
    
    def test_user_str(self):
        """测试用户字符串表示"""
        self.assertEqual(str(self.user), 'testuser')
```

### TypeScript单元测试
```typescript
import { describe, it, expect, beforeEach } from 'vitest'
import { mount } from '@vue/test-utils'
import UserCard from '@/components/UserCard.vue'

describe('UserCard.vue', () => {
  beforeEach(() => {
    // 测试前准备
  })

  it('renders user name correctly', () => {
    const wrapper = mount(UserCard, {
      props: {
        user: { id: 1, username: 'john', email: 'john@example.com' }
      }
    })
    expect(wrapper.text()).toContain('john')
  })
})
```

---

## 11. 日志规范

### 日志级别
- `DEBUG`: 开发调试信息
- `INFO`: 重要业务信息
- `WARNING`: 警告信息
- `ERROR`: 错误信息
- `CRITICAL`: 严重错误

### Python日志记录
```python
import logging

logger = logging.getLogger(__name__)

def detect_smoke(image_path: str) -> List[Detection]:
    logger.info(f"Starting smoke detection for {image_path}")
    
    try:
        results = model.predict(image_path)
        logger.info(f"Detection completed with {len(results)} objects found")
        return results
    except Exception as e:
        logger.error(f"Detection failed: {str(e)}", exc_info=True)
        raise
```

---

## 12. 环境配置规范

### .env 文件
```env
# Django配置
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1

# 数据库
DB_ENGINE=django.db.backends.mysql
DB_NAME=smoke_detection
DB_USER=root
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=3306

# Redis
REDIS_URL=redis://localhost:6379/0

# JWT配置
JWT_SECRET=your-jwt-secret
JWT_ALGORITHM=HS256
JWT_EXPIRATION=3600

# 文件存储
MEDIA_ROOT=/path/to/media
MEDIA_URL=/media/
MAX_UPLOAD_SIZE=104857600

# YOLOv8模型
MODEL_PATH=/path/to/model.pt
DEVICE=cuda  # cuda or cpu
```

---

## 11. 数据库开发规范

### 11.1 模型定义规范

**必须遵守的规则：**

```python
from django.db import models

class ExampleModel(models.Model):
    """
    模型说明 - 必须包含中文描述
    
    详细说明这个模型的用途、职责和业务场景
    """
    
    # 字段分组注释
    # === 基本信息 ===
    name = models.CharField(
        max_length=100,
        verbose_name='名称',        # ✅ 必须：中文verbose_name
        help_text='用户姓名或显示名称',  # ✅ 推荐：详细说明
        db_index=True,              # ✅ 按需添加索引
    )
    
    # === 状态字段 ===
    STATUS_CHOICES = [  # ✅ 推荐：choices定义在字段前
        ('active', '激活'),
        ('inactive', '未激活'),
        ('deleted', '已删除'),
    ]
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='active',
        verbose_name='状态',
        help_text='账户状态',
        db_index=True,  # ✅ 常查询字段添加索引
    )
    
    # === 关联字段 ===
    user = models.ForeignKey(
        'auth.User',
        on_delete=models.CASCADE,  # ✅ 明确指定删除策略
        related_name='examples',    # ✅ 指定反向关系名
        verbose_name='用户',
    )
    
    # === 时间字段 ===
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='创建时间',
        db_index=True,  # ✅ 常用于排序的字段添加索引
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='更新时间',
    )
    
    class Meta:
        db_table = 'example_models'  # ✅ 必须：明确指定表名
        verbose_name = '示例模型'      # ✅ 必须：中文名称
        verbose_name_plural = '示例模型'  # ✅ 必须
        ordering = ['-created_at']    # ✅ 推荐：默认排序
        indexes = [  # ✅ 推荐：复合索引
            models.Index(fields=['status', 'created_at']),
            models.Index(fields=['user', 'status']),
        ]
        unique_together = [  # ✅ 按需：唯一性约束
            ['user', 'name']
        ]
    
    def __str__(self):
        """字符串表示 - 必须实现"""
        return f"{self.name} ({self.status})"
    
    def save(self, *args, **kwargs):
        """保存前的验证逻辑"""
        self.full_clean()  # ✅ 推荐：保存前验证
        super().save(*args, **kwargs)
```

**字段命名规范：**
- ✅ 使用 `snake_case` 命名
- ✅ 布尔字段：`is_active`, `has_permission`, `can_edit`
- ✅ 时间字段：`created_at`, `updated_at`, `deleted_at`, `published_at`
- ✅ 外键字段：使用单数名词 `user`, `category`, `parent`
- ✅ 多对多字段：使用复数名词 `tags`, `members`, `permissions`
- ❌ 避免使用缩写（除非是公认的：`url`, `ip`, `id`）

### 11.2 数据库查询规范

**优化查询性能：**

```python
# ✅ 推荐：使用 select_related 预加载外键
users = User.objects.select_related('profile').all()

# ✅ 推荐：使用 prefetch_related 预加载多对多
posts = Post.objects.prefetch_related('tags', 'comments').all()

# ✅ 推荐：只查询需要的字段
users = User.objects.values('id', 'username', 'email')

# ✅ 推荐：使用 only() 限制查询字段
users = User.objects.only('username', 'email')

# ✅ 推荐：使用 defer() 排除大字段
users = User.objects.defer('profile_image', 'bio')

# ✅ 推荐：使用 exists() 检查存在性
if User.objects.filter(email=email).exists():
    pass

# ✅ 推荐：使用 count() 获取数量
total = User.objects.filter(is_active=True).count()

# ❌ 避免：在循环中查询（N+1问题）
for user in users:
    profile = user.profile  # 每次都查询数据库

# ✅ 正确做法
users = User.objects.select_related('profile').all()
for user in users:
    profile = user.profile  # 已预加载，不会再次查询
```

### 11.3 数据库文档同步规范

**⚠️ 强制规则：任何数据库变更必须更新文档**

```bash
# 1. 修改 models.py 后创建 migration
python manage.py makemigrations

# 2. 应用 migration
python manage.py migrate

# 3. 【必须】重新生成数据库文档
python backend/scripts/generate_db_docs.py -m "变更说明"

# 变更说明示例：
# - "添加用户积分字段"
# - "修改订单状态choices"
# - "添加商品分类表"
# - "删除过期的临时表"
```

**文档引用规则：**
- 📖 开发前必读：[docs/database/DATABASE.md](../docs/database/DATABASE.md)
- 📝 查看变更历史：[docs/database/CHANGELOG.md](../docs/database/CHANGELOG.md)

---

## 12. API开发规范

### 12.1 RESTful API设计

**URL命名规范：**
```
✅ /api/users/              - 用户列表
✅ /api/users/{id}/         - 用户详情
✅ /api/users/{id}/profile/ - 用户资料
✅ /api/detection-tasks/    - 检测任务列表

❌ /api/get_users/          - 动词不应出现在URL
❌ /api/user/               - 应使用复数
❌ /api/detection_tasks/    - 使用中划线，不用下划线
```

**HTTP方法使用：**
```
GET     /api/users/         - 获取列表
POST    /api/users/         - 创建
GET     /api/users/{id}/    - 获取详情
PUT     /api/users/{id}/    - 完整更新
PATCH   /api/users/{id}/    - 部分更新
DELETE  /api/users/{id}/    - 删除
```

### 12.2 视图开发规范

**必须添加 Swagger 文档注解：**

```python
from rest_framework import viewsets, status
from rest_framework.decorators import action
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

class UserViewSet(viewsets.ModelViewSet):
    """
    用户管理视图集
    
    提供用户的增删改查功能
    """
    
    queryset = User.objects.all()
    serializer_class = UserSerializer
    
    @swagger_auto_schema(
        operation_summary="获取用户列表",
        operation_description="""
        获取系统中所有用户的列表信息
        
        支持分页、搜索和过滤功能
        """,
        manual_parameters=[
            openapi.Parameter(
                'status',
                openapi.IN_QUERY,
                description="用户状态过滤",
                type=openapi.TYPE_STRING,
                enum=['active', 'inactive']
            ),
            openapi.Parameter(
                'search',
                openapi.IN_QUERY,
                description="搜索用户名或邮箱",
                type=openapi.TYPE_STRING
            ),
        ],
        responses={
            200: UserSerializer(many=True),
            401: '未授权访问',
            403: '权限不足',
        },
        tags=['用户管理']
    )
    def list(self, request):
        """列表查询"""
        queryset = self.filter_queryset(self.get_queryset())
        page = self.paginate_queryset(queryset)
        serializer = self.get_serializer(page, many=True)
        return self.get_paginated_response(serializer.data)
    
    @swagger_auto_schema(
        operation_summary="创建用户",
        request_body=UserSerializer,
        responses={
            201: UserSerializer(),
            400: '请求参数错误',
        },
        tags=['用户管理']
    )
    def create(self, request):
        """创建用户"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    @action(detail=True, methods=['post'])
    @swagger_auto_schema(
        operation_summary="重置用户密码",
        operation_description="管理员重置指定用户的密码",
        request_body=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            properties={
                'new_password': openapi.Schema(
                    type=openapi.TYPE_STRING,
                    description='新密码'
                ),
            },
            required=['new_password']
        ),
        responses={
            200: '密码重置成功',
            400: '参数错误',
            404: '用户不存在',
        },
        tags=['用户管理']
    )
    def reset_password(self, request, pk=None):
        """重置密码"""
        user = self.get_object()
        new_password = request.data.get('new_password')
        user.set_password(new_password)
        user.save()
        return Response({'message': '密码重置成功'})
```

### 12.3 序列化器规范

```python
from rest_framework import serializers

class UserSerializer(serializers.ModelSerializer):
    """
    用户序列化器
    
    用于用户信息的序列化和反序列化
    """
    
    # 自定义字段
    full_name = serializers.SerializerMethodField(
        help_text='用户全名'
    )
    avatar_url = serializers.SerializerMethodField(
        help_text='头像完整URL'
    )
    
    class Meta:
        model = User
        fields = [
            'id', 'username', 'email', 'phone',
            'full_name', 'avatar_url', 'created_at'
        ]
        read_only_fields = ['id', 'created_at']
        extra_kwargs = {
            'email': {
                'required': True,
                'help_text': '用户邮箱地址',
                'error_messages': {
                    'required': '邮箱不能为空',
                    'invalid': '邮箱格式不正确',
                }
            },
            'username': {
                'help_text': '用户名，3-20个字符',
                'min_length': 3,
                'max_length': 20,
            }
        }
    
    def get_full_name(self, obj):
        """获取用户全名"""
        return f"{obj.first_name} {obj.last_name}".strip()
    
    def get_avatar_url(self, obj):
        """获取头像完整URL"""
        if obj.avatar:
            request = self.context.get('request')
            return request.build_absolute_uri(obj.avatar.url)
        return None
    
    def validate_email(self, value):
        """邮箱验证"""
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError('该邮箱已被注册')
        return value
```

### 12.4 API文档同步规范

**⚠️ 强制规则：创建或修改API必须更新文档**

1. **在代码中添加完整的 Swagger 注解**（见上方示例）
2. **手动更新 API 参考文档**：
   - 编辑 `docs/api/API_REFERENCE.md`
   - 添加接口的详细说明、使用示例
   - 说明特殊情况和注意事项

**文档引用规则：**
- 📖 开发前必读：[docs/api/API_REFERENCE.md](../docs/api/API_REFERENCE.md)
- 🔍 在线文档：访问 `/api/docs/` (Swagger) 或 `/api/redoc/` (ReDoc)

---

## 13. 服务层开发规范

### 13.1 服务类设计

**业务逻辑应放在服务层，而非视图层：**

```python
import logging
from typing import Optional, List, Dict, Any
from django.db import transaction

logger = logging.getLogger(__name__)


class UserService:
    """
    用户服务类
    
    处理用户相关的业务逻辑
    """
    
    def __init__(self):
        """初始化服务"""
        self.logger = logging.getLogger(self.__class__.__name__)
    
    def create_user(
        self,
        username: str,
        email: str,
        password: str,
        **extra_fields
    ) -> User:
        """
        创建新用户
        
        Args:
            username: 用户名
            email: 邮箱地址
            password: 密码
            **extra_fields: 其他字段
            
        Returns:
            User: 创建的用户对象
            
        Raises:
            ValueError: 参数验证失败
            IntegrityError: 数据库约束冲突
        """
        self.logger.info(f"开始创建用户: {username}")
        
        try:
            with transaction.atomic():
                # 验证参数
                self._validate_username(username)
                self._validate_email(email)
                
                # 创建用户
                user = User.objects.create_user(
                    username=username,
                    email=email,
                    password=password,
                    **extra_fields
                )
                
                # 创建用户资料
                UserProfile.objects.create(user=user)
                
                self.logger.info(f"用户创建成功: {user.id}")
                return user
                
        except ValueError as e:
            self.logger.error(f"参数验证失败: {e}")
            raise
        except Exception as e:
            self.logger.exception(f"创建用户失败: {e}")
            raise
    
    def _validate_username(self, username: str) -> None:
        """验证用户名"""
        if len(username) < 3:
            raise ValueError("用户名至少3个字符")
        if User.objects.filter(username=username).exists():
            raise ValueError("用户名已存在")
    
    def _validate_email(self, email: str) -> None:
        """验证邮箱"""
        if User.objects.filter(email=email).exists():
            raise ValueError("邮箱已被注册")
```

### 13.2 服务层调用

**在视图中调用服务：**

```python
from services.user_service import UserService

class UserViewSet(viewsets.ModelViewSet):
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.user_service = UserService()
    
    def create(self, request):
        """创建用户"""
        try:
            user = self.user_service.create_user(
                username=request.data.get('username'),
                email=request.data.get('email'),
                password=request.data.get('password'),
            )
            serializer = self.get_serializer(user)
            return Response(serializer.data, status=201)
        except ValueError as e:
            return Response({'error': str(e)}, status=400)
        except Exception as e:
            logger.exception(f"创建用户失败: {e}")
            return Response(
                {'error': '服务器内部错误'},
                status=500
            )
```

---

## 14. 日志记录规范

### 14.1 日志级别使用

```python
import logging

logger = logging.getLogger(__name__)

# DEBUG - 详细的调试信息
logger.debug(f"查询参数: {params}")

# INFO - 一般信息
logger.info(f"用户登录成功: {user.username}")

# WARNING - 警告信息
logger.warning(f"用户尝试访问未授权资源: {resource}")

# ERROR - 错误信息
logger.error(f"处理失败: {error_message}")

# CRITICAL - 严重错误
logger.critical(f"数据库连接失败: {db_error}")

# 异常信息（包含堆栈）
try:
    risky_operation()
except Exception as e:
    logger.exception(f"操作失败: {e}")  # 自动包含堆栈信息
```

### 14.2 日志内容规范

**✅ 推荐的日志内容：**
```python
# 包含上下文信息
logger.info(f"用户 {user_id} 创建了检测任务 {task_id}")

# 包含关键参数
logger.error(f"文件上传失败: filename={filename}, size={size}, error={error}")

# 性能监控
start_time = time.time()
result = process_data()
duration = time.time() - start_time
logger.info(f"数据处理完成: 耗时 {duration:.2f}秒, 处理 {count} 条记录")
```

**❌ 避免的日志内容：**
```python
# 避免记录敏感信息
logger.info(f"用户密码: {password}")  # ❌
logger.info(f"JWT Token: {token}")    # ❌

# 避免无意义的日志
logger.info("进入函数")  # ❌
logger.info("处理中...")  # ❌
```

---

**规范版本:** 2.0  
**最后更新:** 2026年1月7日
