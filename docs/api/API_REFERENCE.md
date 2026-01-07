# API 接口文档

**生成时间：** 2026年1月7日  
**API版本：** v1  
**基础URL：** `http://localhost:8000/api`

---

## 📖 文档说明

本文档详细描述了吸烟识别系统的所有API接口，包括请求参数、响应格式、使用示例等。

### 在线文档

- **Swagger UI:** [http://localhost:8000/api/docs/](http://localhost:8000/api/docs/)
- **ReDoc:** [http://localhost:8000/api/redoc/](http://localhost:8000/api/redoc/)

### 认证方式

系统使用 JWT (JSON Web Token) 进行身份认证。

**请求头格式：**
```http
Authorization: Bearer <your_jwt_token>
```

---

## 🔐 认证模块 (Authentication)

### 1. 用户注册

**接口：** `POST /api/auth/register/`

**描述：** 创建新用户账户

**请求参数：**
```json
{
  "username": "user123",
  "email": "user@example.com",
  "password": "SecurePass123!",
  "password_confirm": "SecurePass123!",
  "phone": "13800138000",
  "nickname": "测试用户"
}
```

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| username | string | ✓ | 用户名，3-20个字符 |
| email | string | ✓ | 邮箱地址 |
| password | string | ✓ | 密码，至少8个字符 |
| password_confirm | string | ✓ | 确认密码 |
| phone | string | - | 手机号码 |
| nickname | string | - | 昵称 |

**响应示例：**
```json
{
  "code": 200,
  "message": "注册成功",
  "data": {
    "id": 1,
    "username": "user123",
    "email": "user@example.com",
    "phone": "13800138000",
    "nickname": "测试用户",
    "created_at": "2026-01-07T10:00:00Z"
  }
}
```

**状态码：**
- `200` - 注册成功
- `400` - 参数错误（用户名已存在、邮箱已注册、密码不一致等）

---

### 2. 用户登录

**接口：** `POST /api/auth/login/`

**描述：** 用户登录获取JWT令牌

**请求参数：**
```json
{
  "username": "user123",
  "password": "SecurePass123!"
}
```

**响应示例：**
```json
{
  "code": 200,
  "message": "登录成功",
  "data": {
    "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
    "user": {
      "id": 1,
      "username": "user123",
      "email": "user@example.com",
      "user_type": "user"
    }
  }
}
```

**状态码：**
- `200` - 登录成功
- `401` - 用户名或密码错误
- `403` - 账户已被禁用

---

### 3. 刷新令牌

**接口：** `POST /api/auth/token/refresh/`

**描述：** 使用refresh token获取新的access token

**请求参数：**
```json
{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

**响应示例：**
```json
{
  "code": 200,
  "data": {
    "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
  }
}
```

---

### 4. 获取用户信息

**接口：** `GET /api/auth/user/`

**描述：** 获取当前登录用户的详细信息

**请求头：**
```http
Authorization: Bearer <access_token>
```

**响应示例：**
```json
{
  "code": 200,
  "data": {
    "id": 1,
    "username": "user123",
    "email": "user@example.com",
    "phone": "13800138000",
    "nickname": "测试用户",
    "avatar": "/media/avatars/user_avatar.jpg",
    "user_type": "user",
    "status": "0",
    "created_at": "2026-01-07T10:00:00Z"
  }
}
```

---

### 5. 更新用户信息

**接口：** `PUT /api/auth/user/`

**描述：** 更新当前登录用户的资料

**请求参数：**
```json
{
  "nickname": "新昵称",
  "phone": "13900139000",
  "avatar": "<file>",
  "bio": "个人简介"
}
```

**响应示例：**
```json
{
  "code": 200,
  "message": "更新成功",
  "data": {
    "id": 1,
    "nickname": "新昵称",
    "phone": "13900139000"
  }
}
```

---

## 🎯 检测模块 (Detection)

### 1. 创建检测任务

**接口：** `POST /api/detection/tasks/`

**描述：** 创建图片或视频检测任务

**请求类型：** `multipart/form-data`

**请求参数：**
```
task_name: string (必填) - 任务名称
detection_type: string (必填) - 检测类型 (image/video)
input_file: file (必填) - 上传的图片或视频文件
confidence_threshold: float (可选) - 置信度阈值，默认0.5
```

**cURL示例：**
```bash
curl -X POST http://localhost:8000/api/detection/tasks/ \
  -H "Authorization: Bearer <token>" \
  -F "task_name=办公室检测" \
  -F "detection_type=image" \
  -F "input_file=@/path/to/image.jpg" \
  -F "confidence_threshold=0.6"
```

**响应示例：**
```json
{
  "code": 200,
  "message": "任务创建成功",
  "data": {
    "id": 123,
    "task_name": "办公室检测",
    "detection_type": "image",
    "status": "pending",
    "confidence_threshold": 0.6,
    "created_at": "2026-01-07T10:30:00Z"
  }
}
```

---

### 2. 获取任务列表

**接口：** `GET /api/detection/tasks/`

**描述：** 获取当前用户的所有检测任务

**查询参数：**

| 参数 | 类型 | 说明 | 示例 |
|------|------|------|------|
| page | integer | 页码，默认1 | `?page=2` |
| page_size | integer | 每页数量，默认10 | `?page_size=20` |
| status | string | 状态过滤 | `?status=completed` |
| detection_type | string | 类型过滤 | `?detection_type=video` |
| search | string | 搜索任务名称 | `?search=办公室` |
| ordering | string | 排序字段 | `?ordering=-created_at` |

**可用的 status 值：**
- `pending` - 待处理
- `processing` - 处理中
- `completed` - 已完成
- `failed` - 失败
- `cancelled` - 已取消

**响应示例：**
```json
{
  "code": 200,
  "data": {
    "count": 50,
    "next": "http://localhost:8000/api/detection/tasks/?page=3",
    "previous": "http://localhost:8000/api/detection/tasks/?page=1",
    "results": [
      {
        "id": 123,
        "task_name": "办公室检测",
        "detection_type": "image",
        "status": "completed",
        "detection_count": 5,
        "confidence_threshold": 0.6,
        "processing_time": 2.35,
        "created_at": "2026-01-07T10:30:00Z",
        "completed_at": "2026-01-07T10:30:05Z"
      }
    ]
  }
}
```

---

### 3. 获取任务详情

**接口：** `GET /api/detection/tasks/{id}/`

**描述：** 获取指定检测任务的详细信息

**响应示例：**
```json
{
  "code": 200,
  "data": {
    "id": 123,
    "user": {
      "id": 1,
      "username": "user123"
    },
    "task_name": "办公室检测",
    "detection_type": "image",
    "status": "completed",
    "input_file": "/media/uploads/image/2026/01/07/office.jpg",
    "input_file_name": "office.jpg",
    "input_file_size": 2048576,
    "output_file": "/media/results/2026/01/07/office_result.jpg",
    "output_file_name": "office_result.jpg",
    "confidence_threshold": 0.6,
    "detection_count": 5,
    "total_frames": 1,
    "processed_frames": 1,
    "processing_time": 2.35,
    "extra_data": {
      "detections": [
        {
          "class": "smoking",
          "confidence": 0.85,
          "bbox": [100, 150, 200, 300]
        }
      ]
    },
    "created_at": "2026-01-07T10:30:00Z",
    "started_at": "2026-01-07T10:30:01Z",
    "completed_at": "2026-01-07T10:30:05Z"
  }
}
```

---

### 4. 删除检测任务

**接口：** `DELETE /api/detection/tasks/{id}/`

**描述：** 删除指定的检测任务及相关文件

**响应示例：**
```json
{
  "code": 200,
  "message": "任务已删除"
}
```

---

### 5. 取消检测任务

**接口：** `POST /api/detection/tasks/{id}/cancel/`

**描述：** 取消正在处理中的检测任务

**响应示例：**
```json
{
  "code": 200,
  "message": "任务已取消",
  "data": {
    "id": 123,
    "status": "cancelled"
  }
}
```

---

## 📹 摄像头模块 (Camera)

### 1. 获取摄像头列表

**接口：** `GET /api/camera/configs/`

**描述：** 获取所有配置的摄像头

**查询参数：**

| 参数 | 类型 | 说明 |
|------|------|------|
| is_active | boolean | 过滤激活状态 |
| is_online | boolean | 过滤在线状态 |
| area | string | 按监控区域过滤 |

**响应示例：**
```json
{
  "code": 200,
  "data": [
    {
      "id": 1,
      "name": "办公室摄像头1",
      "location": "A栋3楼办公区",
      "area": "office",
      "camera_url": "rtsp://192.168.1.100:554/stream",
      "is_active": true,
      "is_online": true,
      "confidence_threshold": 0.5,
      "total_detection_count": 125,
      "last_detection_time": "2026-01-07T14:30:00Z",
      "created_at": "2026-01-01T00:00:00Z"
    }
  ]
}
```

---

### 2. 创建摄像头配置

**接口：** `POST /api/camera/configs/`

**描述：** 添加新的摄像头配置

**请求参数：**
```json
{
  "name": "办公室摄像头2",
  "location": "B栋2楼会议室",
  "area": "office",
  "camera_url": "rtsp://192.168.1.101:554/stream",
  "confidence_threshold": 0.6,
  "description": "会议室监控摄像头"
}
```

**响应示例：**
```json
{
  "code": 200,
  "message": "摄像头配置创建成功",
  "data": {
    "id": 2,
    "name": "办公室摄像头2",
    "location": "B栋2楼会议室",
    "is_active": true,
    "is_online": false
  }
}
```

---

### 3. 开始实时检测

**接口：** `POST /api/camera/configs/{id}/start/`

**描述：** 开始对指定摄像头进行实时检测

**响应示例：**
```json
{
  "code": 200,
  "message": "实时检测已启动",
  "data": {
    "camera_id": 1,
    "session_id": 45,
    "status": "running"
  }
}
```

---

### 4. 停止实时检测

**接口：** `POST /api/camera/configs/{id}/stop/`

**描述：** 停止指定摄像头的实时检测

**响应示例：**
```json
{
  "code": 200,
  "message": "实时检测已停止",
  "data": {
    "camera_id": 1,
    "session_id": 45,
    "detection_count": 23,
    "duration": 3600
  }
}
```

---

### 5. 获取检测会话列表

**接口：** `GET /api/camera/sessions/`

**描述：** 获取摄像头检测会话历史

**响应示例：**
```json
{
  "code": 200,
  "data": [
    {
      "id": 45,
      "camera": {
        "id": 1,
        "name": "办公室摄像头1"
      },
      "status": "stopped",
      "detection_count": 23,
      "frame_count": 108000,
      "avg_confidence": 0.72,
      "avg_fps": 30.0,
      "started_at": "2026-01-07T10:00:00Z",
      "ended_at": "2026-01-07T11:00:00Z",
      "duration": 3600
    }
  ]
}
```

---

## 📊 数据分析模块 (Analytics)

### 1. 获取统计概览

**接口：** `GET /api/analytics/overview/`

**描述：** 获取系统整体统计数据

**响应示例：**
```json
{
  "code": 200,
  "data": {
    "total_tasks": 1250,
    "total_detections": 5678,
    "active_cameras": 12,
    "today_detections": 89,
    "detection_rate": 0.045,
    "avg_confidence": 0.73
  }
}
```

---

### 2. 获取检测趋势

**接口：** `GET /api/analytics/trends/`

**描述：** 获取检测数量随时间变化的趋势

**查询参数：**

| 参数 | 类型 | 说明 |
|------|------|------|
| start_date | date | 开始日期 (YYYY-MM-DD) |
| end_date | date | 结束日期 (YYYY-MM-DD) |
| granularity | string | 粒度 (hour/day/week/month) |

**响应示例：**
```json
{
  "code": 200,
  "data": {
    "labels": ["2026-01-01", "2026-01-02", "2026-01-03"],
    "detections": [45, 67, 52],
    "tasks": [12, 15, 13]
  }
}
```

---

## 📝 统一响应格式

### 成功响应

```json
{
  "code": 200,
  "message": "操作成功",
  "data": {
    // 实际数据
  }
}
```

### 错误响应

```json
{
  "code": 400,
  "message": "错误描述",
  "errors": {
    "field_name": ["具体错误信息"]
  }
}
```

### 常见状态码

| 状态码 | 说明 |
|--------|------|
| 200 | 请求成功 |
| 201 | 创建成功 |
| 204 | 删除成功（无返回内容） |
| 400 | 请求参数错误 |
| 401 | 未认证（需要登录） |
| 403 | 无权限访问 |
| 404 | 资源不存在 |
| 500 | 服务器内部错误 |

---

## 🔍 使用示例

### Python 示例

```python
import requests

# 基础配置
BASE_URL = "http://localhost:8000/api"
token = "your_jwt_token_here"
headers = {
    "Authorization": f"Bearer {token}"
}

# 1. 获取任务列表
response = requests.get(
    f"{BASE_URL}/detection/tasks/",
    headers=headers,
    params={"status": "completed", "page": 1}
)
tasks = response.json()

# 2. 创建检测任务
files = {"input_file": open("test.jpg", "rb")}
data = {
    "task_name": "测试检测",
    "detection_type": "image",
    "confidence_threshold": 0.6
}
response = requests.post(
    f"{BASE_URL}/detection/tasks/",
    headers=headers,
    data=data,
    files=files
)
result = response.json()

# 3. 获取任务详情
task_id = result["data"]["id"]
response = requests.get(
    f"{BASE_URL}/detection/tasks/{task_id}/",
    headers=headers
)
task_detail = response.json()
```

### JavaScript 示例

```javascript
const BASE_URL = 'http://localhost:8000/api';
const token = 'your_jwt_token_here';

// 获取任务列表
async function getTasks() {
  const response = await fetch(`${BASE_URL}/detection/tasks/`, {
    headers: {
      'Authorization': `Bearer ${token}`
    }
  });
  const data = await response.json();
  return data;
}

// 创建检测任务
async function createTask(file) {
  const formData = new FormData();
  formData.append('task_name', '测试检测');
  formData.append('detection_type', 'image');
  formData.append('input_file', file);
  formData.append('confidence_threshold', '0.6');
  
  const response = await fetch(`${BASE_URL}/detection/tasks/`, {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${token}`
    },
    body: formData
  });
  
  return await response.json();
}
```

---

## ⚠️ 注意事项

1. **认证令牌：** 除注册和登录接口外，所有接口都需要在请求头中携带 JWT token
2. **文件上传：** 上传文件时使用 `multipart/form-data` 格式
3. **分页：** 列表接口默认分页，使用 `page` 和 `page_size` 参数控制
4. **时间格式：** 所有时间字段使用 ISO 8601 格式（UTC时区）
5. **文件路径：** 返回的文件路径为相对路径，需拼接 `MEDIA_URL` 获取完整URL

---

**文档维护：** 任何API变更必须同步更新此文档  
**在线文档：** 推荐使用 Swagger UI 查看实时API文档
