# Camera 模块

## 📋 模块概述

摄像头管理模块，负责实时视频流的接入、管理和实时吸烟行为检测，支持RTSP、HTTP流和本地摄像头。

---

## 🎯 核心功能

1. **摄像头配置** - 添加、编辑、删除摄像头配置
2. **实时检测** - 启动和停止实时检测会话
3. **多源支持** - RTSP流、HTTP流、视频文件、本地摄像头
4. **检测会话** - 记录检测历史和统计信息
5. **状态监控** - 摄像头在线状态和健康检查
6. **区域管理** - 按监控区域分类管理摄像头

---

## 📊 数据模型

### 1. CameraConfig 模型

**数据库表：** `camera_configs`

**核心字段：**
- `name` - 摄像头名称
- `location` - 安装位置
- `area` - 监控区域（office/lobby/entrance等）
- `camera_url` - RTSP/HTTP流地址
- `video_file` - 视频文件（用于测试）
- `camera_index` - 本地摄像头索引
- `is_active` - 是否启用
- `is_online` - 是否在线
- `confidence_threshold` - 检测置信度阈值
- `total_detection_count` - 累计检测数量

### 2. CameraDetectionSession 模型

**数据库表：** `camera_detection_sessions`

**核心字段：**
- `camera` - 关联的摄像头配置
- `status` - 会话状态（running/stopped/error）
- `detection_count` - 本次检测数量
- `frame_count` - 处理帧数
- `avg_confidence` - 平均置信度
- `avg_fps` - 平均帧率
- `started_at` / `ended_at` - 会话时间范围

**详细定义：** 参考 [docs/database/DATABASE.md](../../docs/database/DATABASE.md#camera)

---

## 🔌 API接口

| 方法 | 路径 | 功能 | 认证 |
|------|------|------|------|
| GET | `/api/camera/configs/` | 获取摄像头列表 | ✓ |
| POST | `/api/camera/configs/` | 创建摄像头配置 | ✓ |
| GET | `/api/camera/configs/{id}/` | 获取摄像头详情 | ✓ |
| PUT/PATCH | `/api/camera/configs/{id}/` | 更新摄像头配置 | ✓ |
| DELETE | `/api/camera/configs/{id}/` | 删除摄像头配置 | ✓ |
| POST | `/api/camera/configs/{id}/start/` | 开始实时检测 | ✓ |
| POST | `/api/camera/configs/{id}/stop/` | 停止实时检测 | ✓ |
| GET | `/api/camera/sessions/` | 获取检测会话列表 | ✓ |
| GET | `/api/camera/sessions/{id}/` | 获取会话详情 | ✓ |

**详细文档：** 参考 [docs/api/API_REFERENCE.md](../../docs/api/API_REFERENCE.md#摄像头模块)

---

## 🏗️ 架构设计

```
camera/
├── models.py              # 数据模型定义
├── serializers.py         # 序列化器（如存在）
├── views.py               # API视图
├── urls.py                # 路由配置
├── admin.py               # 后台管理
└── migrations/            # 数据库迁移
```

---

## 🎥 视频源类型

### 1. RTSP 流

**适用场景：** 网络摄像头、NVR/DVR设备

```python
camera = CameraConfig.objects.create(
    name='办公室摄像头1',
    location='A栋3楼',
    area='office',
    camera_url='rtsp://192.168.1.100:554/stream1'
)

# 获取视频源
source = camera.get_camera_source()
# 返回: 'rtsp://192.168.1.100:554/stream1'

source_type = camera.get_source_type()
# 返回: 'url'
```

### 2. HTTP 流

**适用场景：** Web摄像头、在线视频流

```python
camera = CameraConfig.objects.create(
    name='前台摄像头',
    camera_url='http://192.168.1.101:8080/video'
)
```

### 3. 视频文件

**适用场景：** 测试、演示、离线处理

```python
camera = CameraConfig.objects.create(
    name='测试视频',
    video_file='camera_videos/test.mp4'
)

source = camera.get_camera_source()
# 返回: 'media/camera_videos/test.mp4'

source_type = camera.get_source_type()
# 返回: 'file'
```

### 4. 本地摄像头

**适用场景：** 本地USB摄像头、笔记本内置摄像头

```python
camera = CameraConfig.objects.create(
    name='本地摄像头',
    camera_index=0  # 0为默认摄像头
)

source = camera.get_camera_source()
# 返回: 0

source_type = camera.get_source_type()
# 返回: 'local'
```

---

## 💻 使用示例

### 1. 创建摄像头配置

```python
from apps.camera.models import CameraConfig

# RTSP摄像头
camera = CameraConfig.objects.create(
    name='办公室摄像头1',
    location='A栋3楼办公区',
    area='office',
    camera_url='rtsp://admin:password@192.168.1.100:554/stream',
    confidence_threshold=0.6,
    description='主办公区监控'
)

print(f"摄像头已创建: {camera.id}")
```

### 2. 启动实时检测

```python
from apps.camera.models import CameraConfig, CameraDetectionSession

camera = CameraConfig.objects.get(id=1)

# 创建检测会话
session = CameraDetectionSession.objects.create(
    camera=camera,
    status='running'
)

# 开始检测（伪代码，实际需要异步处理）
from services.camera_service import CameraService

service = CameraService()
service.start_detection(camera, session)
```

### 3. 处理视频流

```python
import cv2
from services.detector import SmokeDetector

# 初始化检测器
detector = SmokeDetector(model_path='models/yolov8.pt')

# 获取摄像头配置
camera = CameraConfig.objects.get(id=1)
source = camera.get_camera_source()

# 打开视频流
cap = cv2.VideoCapture(source)

frame_count = 0
detection_count = 0

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    
    # 每秒检测一次（假设30fps）
    if frame_count % 30 == 0:
        result = detector.detect_image(
            image=frame,
            conf_threshold=camera.confidence_threshold
        )
        
        if result['detection_count'] > 0:
            detection_count += result['detection_count']
            print(f"检测到吸烟行为: {result['detection_count']}个")
            
            # 保存告警图片
            cv2.imwrite(f'alerts/alert_{frame_count}.jpg', frame)
    
    frame_count += 1

cap.release()

# 更新统计
camera.total_detection_count += detection_count
camera.save()
```

### 4. 查询检测会话

```python
from apps.camera.models import CameraDetectionSession
from datetime import datetime, timedelta

# 获取最近24小时的会话
recent_sessions = CameraDetectionSession.objects.filter(
    started_at__gte=datetime.now() - timedelta(days=1)
).order_by('-started_at')

for session in recent_sessions:
    print(f"摄像头: {session.camera.name}")
    print(f"持续时间: {session.duration}秒")
    print(f"检测数量: {session.detection_count}")
    print(f"平均FPS: {session.avg_fps}")
    print("---")
```

### 5. 监控区域统计

```python
from django.db.models import Count, Sum

# 按区域统计
area_stats = CameraConfig.objects.values('area').annotate(
    camera_count=Count('id'),
    total_detections=Sum('total_detection_count')
)

for stat in area_stats:
    print(f"{stat['area']}: {stat['camera_count']}个摄像头, "
          f"累计检测 {stat['total_detections']}次")
```

---

## 🔄 实时检测流程

### 流程图

```
1. 创建摄像头配置
   ↓
2. 启动检测会话 (start_detection)
   ↓
3. 打开视频流 (cv2.VideoCapture)
   ↓
4. 循环读取帧
   ↓
5. 定期进行检测 (每N帧或每秒)
   ↓
6. 发现吸烟行为 → 记录日志 + 保存告警图片
   ↓
7. WebSocket推送实时通知
   ↓
8. 更新会话统计信息
   ↓
9. 停止检测 (stop_detection)
   ↓
10. 保存会话记录
```

### 异步处理

**使用 Celery 任务：**

```python
from celery import shared_task

@shared_task
def start_camera_detection(camera_id):
    """启动摄像头检测任务"""
    camera = CameraConfig.objects.get(id=camera_id)
    
    # 创建会话
    session = CameraDetectionSession.objects.create(
        camera=camera,
        status='running'
    )
    
    try:
        # 执行检测
        process_camera_stream(camera, session)
    except Exception as e:
        session.status = 'error'
        session.error_message = str(e)
    finally:
        session.ended_at = timezone.now()
        session.save()
```

---

## 📡 WebSocket实时推送

### 消费者

```python
# consumers.py
class CameraConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.camera_id = self.scope['url_route']['kwargs']['camera_id']
        self.room_group_name = f'camera_{self.camera_id}'
        
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        await self.accept()
    
    async def detection_alert(self, event):
        """发送检测告警"""
        await self.send(text_data=json.dumps({
            'type': 'alert',
            'data': event['data']
        }))
```

### 前端连接

```javascript
const ws = new WebSocket(
    `ws://localhost:8000/ws/camera/${cameraId}/`
);

ws.onmessage = function(event) {
    const data = JSON.parse(event.data);
    
    if (data.type === 'alert') {
        console.log('检测到吸烟行为！');
        showAlert(data.data);
    }
};
```

---

## 🛡️ 异常处理

### 连接失败处理

```python
import cv2
import time

def connect_with_retry(camera, max_retries=3):
    """带重试的摄像头连接"""
    source = camera.get_camera_source()
    
    for attempt in range(max_retries):
        cap = cv2.VideoCapture(source)
        
        if cap.isOpened():
            camera.is_online = True
            camera.save()
            return cap
        
        print(f"连接失败，重试 {attempt + 1}/{max_retries}")
        time.sleep(5)
    
    camera.is_online = False
    camera.save()
    raise ConnectionError(f"无法连接到摄像头: {camera.name}")
```

### 帧读取超时

```python
from threading import Thread, Event

class FrameReader:
    def __init__(self, cap, timeout=10):
        self.cap = cap
        self.timeout = timeout
        self.frame = None
        self.ret = False
        self.stopped = Event()
    
    def read(self):
        """带超时的帧读取"""
        thread = Thread(target=self._read_frame)
        thread.start()
        thread.join(self.timeout)
        
        if thread.is_alive():
            self.stopped.set()
            raise TimeoutError("读取帧超时")
        
        return self.ret, self.frame
    
    def _read_frame(self):
        if not self.stopped.is_set():
            self.ret, self.frame = self.cap.read()
```

---

## 🧪 测试用例

```python
from django.test import TestCase
from apps.camera.models import CameraConfig, CameraDetectionSession

class CameraConfigTest(TestCase):
    
    def test_create_rtsp_camera(self):
        """测试创建RTSP摄像头"""
        camera = CameraConfig.objects.create(
            name='测试摄像头',
            camera_url='rtsp://test.com/stream'
        )
        self.assertEqual(camera.get_source_type(), 'url')
    
    def test_session_duration(self):
        """测试会话时长计算"""
        from datetime import datetime, timedelta
        
        session = CameraDetectionSession.objects.create(
            camera=self.camera,
            started_at=datetime.now(),
        )
        session.ended_at = session.started_at + timedelta(hours=1)
        session.save()
        
        self.assertEqual(session.duration, 3600)
```

---

## 📝 常见问题

### Q: RTSP连接失败怎么办？

1. 检查网络连通性：`ping 192.168.1.100`
2. 验证URL格式和认证信息
3. 尝试使用VLC播放器测试RTSP流
4. 检查防火墙设置

```bash
# 测试RTSP流
ffplay -rtsp_transport tcp rtsp://admin:password@192.168.1.100:554/stream
```

### Q: 如何优化实时检测性能？

1. **降低检测频率**：不需要每帧都检测
```python
# 每秒检测2次（假设30fps）
if frame_count % 15 == 0:
    detect(frame)
```

2. **降低分辨率**：
```python
frame = cv2.resize(frame, (640, 480))
```

3. **使用GPU加速**：
```python
detector = SmokeDetector(device='cuda')
```

### Q: 如何批量管理摄像头？

```python
# 批量启用/禁用
CameraConfig.objects.filter(area='office').update(is_active=True)

# 批量设置阈值
CameraConfig.objects.all().update(confidence_threshold=0.7)

# 批量健康检查
for camera in CameraConfig.objects.filter(is_active=True):
    check_camera_health(camera)
```

---

## 🔗 相关文档

- [数据库文档](../../docs/database/DATABASE.md#camera)
- [API接口文档](../../docs/api/API_REFERENCE.md#摄像头模块)
- [检测器代码](../../services/detector.py)
- [代码规范](../../.github/CODING_STANDARDS.md)

---

## 📌 注意事项

1. ⚠️ RTSP流地址包含认证信息，不可泄露
2. ⚠️ 长时间运行需要监控内存占用，定期重启
3. ⚠️ 网络摄像头可能断线，需要重连机制
4. ⚠️ 多个摄像头同时检测需要考虑服务器性能
5. ⚠️ 告警图片需要定期清理，避免磁盘占满

---

**模块维护者：** 开发团队  
**最后更新：** 2026年1月7日
