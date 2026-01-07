# Detection 模块

## 📋 模块概述

检测任务模块，负责图片和视频的吸烟行为检测，基于YOLOv8深度学习模型实现实时和离线检测。

---

## 🎯 核心功能

1. **图片检测** - 上传图片进行吸烟行为识别
2. **视频检测** - 上传视频文件逐帧分析
3. **任务管理** - 检测任务的创建、查询、取消和删除
4. **结果存储** - 检测结果图片/视频的保存和下载
5. **进度追踪** - 实时查看检测进度和状态
6. **视频分段** - 长视频分段处理和关键帧提取

---

## 📊 数据模型

### 1. DetectionTask 模型

**数据库表：** `detection_tasks`

**核心字段：**
- `task_name` - 任务名称
- `detection_type` - 检测类型（image/video/camera）
- `status` - 任务状态（pending/processing/completed/failed/cancelled）
- `input_file` - 输入文件路径
- `output_file` - 输出文件路径
- `confidence_threshold` - 置信度阈值
- `detection_count` - 检测到的吸烟行为数量
- `processing_time` - 处理耗时

### 2. VideoDetectionSegment 模型

**数据库表：** `video_detection_segments`

**用途：** 存储视频检测的分段信息和关键帧

**核心字段：**
- `task` - 关联的检测任务
- `segment_index` - 分段索引
- `start_time` / `end_time` - 时间范围
- `detection_count` - 该段检测数量
- `confidence_avg` - 平均置信度
- `key_frame` - 关键帧图片

**详细定义：** 参考 [docs/database/DATABASE.md](../../docs/database/DATABASE.md#detection)

---

## 🔌 API接口

| 方法 | 路径 | 功能 | 认证 |
|------|------|------|------|
| GET | `/api/detection/tasks/` | 获取任务列表 | ✓ |
| POST | `/api/detection/tasks/` | 创建检测任务 | ✓ |
| GET | `/api/detection/tasks/{id}/` | 获取任务详情 | ✓ |
| DELETE | `/api/detection/tasks/{id}/` | 删除任务 | ✓ |
| POST | `/api/detection/tasks/{id}/cancel/` | 取消任务 | ✓ |

**详细文档：** 参考 [docs/api/API_REFERENCE.md](../../docs/api/API_REFERENCE.md#检测模块)

---

## 🏗️ 架构设计

```
detection/
├── models.py              # 数据模型定义
├── serializers.py         # 序列化器
├── views.py               # API视图
├── urls.py                # 路由配置
├── consumers.py           # WebSocket消费者
├── routing.py             # WebSocket路由
└── migrations/            # 数据库迁移
```

---

## 🔧 服务层

检测功能的核心业务逻辑在 `services/` 目录：

### 1. DetectionService

**文件：** `services/detection_service.py`

**职责：**
- 检测任务的创建和管理
- 文件上传和验证
- 调用检测器进行处理
- 结果保存和响应

**核心方法：**

```python
class DetectionService:
    def create_task(self, user, task_data, file) -> DetectionTask:
        """创建检测任务"""
        
    def process_image(self, task: DetectionTask) -> dict:
        """处理图片检测"""
        
    def process_video(self, task: DetectionTask) -> dict:
        """处理视频检测"""
        
    def cancel_task(self, task_id: int) -> bool:
        """取消任务"""
```

### 2. Detector

**文件：** `services/detector.py`

**职责：**
- YOLOv8模型加载和管理
- 图片推理
- 视频逐帧处理
- 结果格式化

**核心方法：**

```python
class SmokeDetector:
    def __init__(self, model_path: str, device: str = 'cpu'):
        """初始化检测器"""
        
    def detect_image(self, image_path: str, conf_threshold: float) -> dict:
        """检测图片"""
        
    def detect_video(self, video_path: str, conf_threshold: float) -> dict:
        """检测视频"""
        
    def draw_detections(self, image, results) -> np.ndarray:
        """绘制检测框"""
```

---

## 💻 使用示例

### 1. 创建图片检测任务

```python
from services.detection_service import DetectionService

service = DetectionService()

# 创建任务
task = service.create_task(
    user=request.user,
    task_data={
        'task_name': '办公室检测',
        'detection_type': 'image',
        'confidence_threshold': 0.6
    },
    file=uploaded_file
)

# 异步处理
from threading import Thread
thread = Thread(target=service.process_image, args=(task,))
thread.start()
```

### 2. 查询任务状态

```python
from apps.detection.models import DetectionTask

task = DetectionTask.objects.get(id=123)

print(f"状态: {task.status}")
print(f"进度: {task.progress}%")
print(f"检测数量: {task.detection_count}")

if task.is_completed():
    print(f"处理耗时: {task.processing_time}秒")
    print(f"结果文件: {task.output_file.url}")
```

### 3. 获取视频分段信息

```python
from apps.detection.models import VideoDetectionSegment

segments = VideoDetectionSegment.objects.filter(
    task_id=123
).order_by('segment_index')

for segment in segments:
    print(f"分段 {segment.segment_index}:")
    print(f"  时间: {segment.start_time}s - {segment.end_time}s")
    print(f"  检测数: {segment.detection_count}")
    print(f"  平均置信度: {segment.confidence_avg}")
    if segment.key_frame:
        print(f"  关键帧: {segment.key_frame.url}")
```

### 4. 使用检测器

```python
from services.detector import SmokeDetector

# 初始化检测器
detector = SmokeDetector(
    model_path='models/yolov8_smoke.pt',
    device='cuda'  # 或 'cpu'
)

# 检测图片
result = detector.detect_image(
    image_path='uploads/test.jpg',
    conf_threshold=0.5
)

print(f"检测到 {result['detection_count']} 个吸烟行为")
for det in result['detections']:
    print(f"  位置: {det['bbox']}, 置信度: {det['confidence']}")

# 检测视频
result = detector.detect_video(
    video_path='uploads/test.mp4',
    conf_threshold=0.5
)
```

---

## 🎨 WebSocket实时推送

### 消费者配置

**文件：** `consumers.py`

```python
class DetectionConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        """建立连接"""
        self.task_id = self.scope['url_route']['kwargs']['task_id']
        await self.channel_layer.group_add(
            f'detection_{self.task_id}',
            self.channel_name
        )
        await self.accept()
    
    async def detection_update(self, event):
        """发送检测更新"""
        await self.send(text_data=json.dumps(event['data']))
```

### 前端连接

```javascript
const ws = new WebSocket(
    `ws://localhost:8000/ws/detection/${taskId}/`
);

ws.onmessage = function(event) {
    const data = JSON.parse(event.data);
    console.log(`进度: ${data.progress}%`);
    console.log(`状态: ${data.status}`);
};
```

---

## 📁 文件处理

### 支持的文件格式

**图片：**
- JPEG (.jpg, .jpeg)
- PNG (.png)
- BMP (.bmp)

**视频：**
- MP4 (.mp4)
- AVI (.avi)
- MOV (.mov)

### 文件大小限制

配置文件：`config/settings.py`

```python
# 文件上传限制
MAX_UPLOAD_SIZE = 100 * 1024 * 1024  # 100MB
```

### 文件存储路径

```
media/
├── uploads/
│   ├── image/          # 上传的图片
│   │   └── 2026/01/07/
│   └── video/          # 上传的视频
│       └── 2026/01/07/
└── results/
    ├── image/          # 检测结果图片
    │   └── 2026/01/07/
    └── video/          # 检测结果视频
        └── 2026/01/07/
```

---

## 🧪 测试用例

### 单元测试示例

```python
from django.test import TestCase
from django.core.files.uploadedfile import SimpleUploadedFile
from apps.detection.models import DetectionTask

class DetectionTaskTest(TestCase):
    
    def test_create_image_task(self):
        """测试创建图片检测任务"""
        task = DetectionTask.objects.create(
            user=self.user,
            task_name='测试任务',
            detection_type='image',
            confidence_threshold=0.5
        )
        self.assertEqual(task.status, 'pending')
        self.assertEqual(task.detection_count, 0)
    
    def test_task_progress(self):
        """测试任务进度计算"""
        task = DetectionTask.objects.create(
            user=self.user,
            total_frames=100,
            processed_frames=50
        )
        self.assertEqual(task.progress, 50.0)
```

---

## 📝 常见问题

### Q: 如何提高检测速度？

1. 使用 GPU（CUDA）而非 CPU
2. 降低置信度阈值（减少检测框数量）
3. 对视频进行降采样（跳帧处理）
4. 使用多线程/多进程并行处理

```python
# 配置GPU使用
detector = SmokeDetector(
    model_path='models/yolov8.pt',
    device='cuda'  # 使用GPU
)
```

### Q: 如何调整检测精度？

调整 `confidence_threshold` 参数：
- 提高阈值（如0.7）：减少误报，但可能漏检
- 降低阈值（如0.3）：提高召回率，但可能增加误报

```python
task = DetectionTask.objects.create(
    confidence_threshold=0.7  # 提高精度
)
```

### Q: 视频检测太慢怎么办？

启用跳帧处理：

```python
def detect_video_with_skip(video_path, skip_frames=5):
    """每隔5帧检测一次"""
    cap = cv2.VideoCapture(video_path)
    frame_count = 0
    
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
            
        if frame_count % skip_frames == 0:
            result = detector.detect_image(frame)
            # 处理结果
            
        frame_count += 1
```

---

## 🔗 相关文档

- [数据库文档](../../docs/database/DATABASE.md#detection)
- [API接口文档](../../docs/api/API_REFERENCE.md#检测模块)
- [检测服务代码](../../services/detection_service.py)
- [检测器代码](../../services/detector.py)
- [代码规范](../../.github/CODING_STANDARDS.md)

---

## 📌 注意事项

1. ⚠️ 修改模型前必须阅读 [DATABASE.md](../../docs/database/DATABASE.md)
2. ⚠️ 大文件上传需要配置 Nginx 的 `client_max_body_size`
3. ⚠️ 长时间运行的检测任务建议使用 Celery 异步处理
4. ⚠️ 检测结果文件需要定期清理，避免磁盘占满
5. ⚠️ YOLOv8模型文件不要提交到Git仓库

---

**模块维护者：** 开发团队  
**最后更新：** 2026年1月7日
