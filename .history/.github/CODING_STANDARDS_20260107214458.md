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

**规范版本:** 1.0  
**最后更新:** 2026年1月7日
