# Analytics 模块

## 📋 模块概述

数据分析模块，提供系统数据的统计分析、趋势展示和报表生成功能。

---

## 🎯 核心功能

1. **统计概览** - 系统整体数据汇总
2. **趋势分析** - 检测数量随时间变化趋势
3. **区域统计** - 按监控区域统计检测情况
4. **热力图** - 检测热点分布可视化
5. **报表生成** - 导出统计报表（CSV/Excel）
6. **实时监控** - 当前系统运行状态

---

## 📊 数据模型

**当前状态：** 模块暂未实现数据模型

**规划中的模型：**
- `AnalyticsRecord` - 分析记录
- `DailyStatistics` - 每日统计
- `AlertRecord` - 告警记录

**详细定义：** 待补充到 [docs/database/DATABASE.md](../../docs/database/DATABASE.md)

---

## 🔌 API接口

**规划中的接口：**

| 方法 | 路径 | 功能 | 状态 |
|------|------|------|------|
| GET | `/api/analytics/overview/` | 获取统计概览 | 🚧 待实现 |
| GET | `/api/analytics/trends/` | 获取趋势数据 | 🚧 待实现 |
| GET | `/api/analytics/heatmap/` | 获取热力图数据 | 🚧 待实现 |
| GET | `/api/analytics/export/` | 导出报表 | 🚧 待实现 |

**详细文档：** 参考 [docs/api/API_REFERENCE.md](../../docs/api/API_REFERENCE.md#数据分析模块)

---

## 🏗️ 架构设计

```
analytics/
├── models.py              # 数据模型（待实现）
├── serializers.py         # 序列化器（待实现）
├── views.py               # API视图
├── urls.py                # 路由配置
├── services.py            # 业务逻辑（建议创建）
└── migrations/            # 数据库迁移
```

---

## 💻 使用示例

### 1. 统计概览（示例实现）

```python
from django.db.models import Count, Avg, Sum
from apps.detection.models import DetectionTask
from apps.camera.models import CameraConfig

def get_overview_statistics():
    """获取统计概览"""
    
    # 任务统计
    total_tasks = DetectionTask.objects.count()
    completed_tasks = DetectionTask.objects.filter(status='completed').count()
    
    # 检测统计
    total_detections = DetectionTask.objects.aggregate(
        total=Sum('detection_count')
    )['total'] or 0
    
    # 摄像头统计
    active_cameras = CameraConfig.objects.filter(
        is_active=True,
        is_online=True
    ).count()
    
    # 今日检测
    from datetime import date
    today_detections = DetectionTask.objects.filter(
        created_at__date=date.today()
    ).aggregate(total=Sum('detection_count'))['total'] or 0
    
    return {
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'total_detections': total_detections,
        'active_cameras': active_cameras,
        'today_detections': today_detections,
    }
```

### 2. 趋势分析

```python
from django.db.models import Count, Sum
from django.db.models.functions import TruncDate
from datetime import datetime, timedelta

def get_detection_trends(start_date, end_date, granularity='day'):
    """
    获取检测趋势
    
    Args:
        start_date: 开始日期
        end_date: 结束日期
        granularity: 粒度 (day/week/month)
    """
    
    queryset = DetectionTask.objects.filter(
        created_at__range=[start_date, end_date],
        status='completed'
    )
    
    if granularity == 'day':
        trends = queryset.annotate(
            date=TruncDate('created_at')
        ).values('date').annotate(
            task_count=Count('id'),
            detection_count=Sum('detection_count')
        ).order_by('date')
    
    # 格式化返回数据
    labels = []
    detections = []
    
    for item in trends:
        labels.append(item['date'].strftime('%Y-%m-%d'))
        detections.append(item['detection_count'] or 0)
    
    return {
        'labels': labels,
        'detections': detections,
    }
```

### 3. 区域统计

```python
from apps.camera.models import CameraConfig

def get_area_statistics():
    """按区域统计检测情况"""
    
    area_stats = CameraConfig.objects.values(
        'area'
    ).annotate(
        camera_count=Count('id'),
        total_detections=Sum('total_detection_count'),
        active_count=Count('id', filter=Q(is_active=True))
    )
    
    # 添加区域名称
    AREA_NAMES = {
        'office': '办公区',
        'lobby': '大厅',
        'entrance': '入口',
        'stairway': '楼梯间',
        'parking': '停车场',
        'outdoor': '室外',
        'other': '其他',
    }
    
    results = []
    for stat in area_stats:
        results.append({
            'area': stat['area'],
            'area_name': AREA_NAMES.get(stat['area'], stat['area']),
            'camera_count': stat['camera_count'],
            'active_count': stat['active_count'],
            'total_detections': stat['total_detections'] or 0,
        })
    
    return results
```

### 4. 热点时段分析

```python
from django.db.models.functions import ExtractHour

def get_hourly_heatmap():
    """获取小时级检测热力图"""
    
    hourly_data = DetectionTask.objects.filter(
        status='completed'
    ).annotate(
        hour=ExtractHour('created_at')
    ).values('hour').annotate(
        count=Count('id'),
        detections=Sum('detection_count')
    ).order_by('hour')
    
    # 初始化24小时数据
    heatmap = [0] * 24
    
    for item in hourly_data:
        heatmap[item['hour']] = item['detections'] or 0
    
    return {
        'hours': list(range(24)),
        'detections': heatmap
    }
```

### 5. 导出报表

```python
import csv
from django.http import HttpResponse
from datetime import datetime

def export_detection_report(start_date, end_date):
    """导出检测报表为CSV"""
    
    # 查询数据
    tasks = DetectionTask.objects.filter(
        created_at__range=[start_date, end_date],
        status='completed'
    ).select_related('user')
    
    # 创建响应
    response = HttpResponse(content_type='text/csv; charset=utf-8-sig')
    filename = f'detection_report_{datetime.now().strftime("%Y%m%d")}.csv'
    response['Content-Disposition'] = f'attachment; filename="{filename}"'
    
    # 写入CSV
    writer = csv.writer(response)
    writer.writerow([
        '任务ID', '任务名称', '用户', '检测类型',
        '检测数量', '处理时间', '创建时间'
    ])
    
    for task in tasks:
        writer.writerow([
            task.id,
            task.task_name,
            task.user.username,
            task.get_detection_type_display(),
            task.detection_count,
            f'{task.processing_time:.2f}秒' if task.processing_time else '-',
            task.created_at.strftime('%Y-%m-%d %H:%M:%S')
        ])
    
    return response
```

---

## 📈 数据可视化

### ECharts 配置示例

```javascript
// 检测趋势折线图
const trendChartOption = {
  title: { text: '检测趋势' },
  xAxis: {
    type: 'category',
    data: labels  // ['2026-01-01', '2026-01-02', ...]
  },
  yAxis: { type: 'value' },
  series: [{
    name: '检测数量',
    type: 'line',
    data: detections,  // [45, 67, 52, ...]
    smooth: true
  }]
};

// 区域饼图
const areaPieOption = {
  title: { text: '区域分布' },
  series: [{
    type: 'pie',
    data: [
      { value: 235, name: '办公区' },
      { value: 156, name: '大厅' },
      { value: 89, name: '入口' },
    ]
  }]
};

// 时段热力图
const heatmapOption = {
  title: { text: '检测热点时段' },
  xAxis: {
    type: 'category',
    data: ['0时', '1时', ..., '23时']
  },
  yAxis: { type: 'value' },
  series: [{
    type: 'bar',
    data: hourlyDetections,
    itemStyle: {
      color: function(params) {
        // 根据数值设置颜色深浅
        const value = params.value;
        const opacity = value / Math.max(...hourlyDetections);
        return `rgba(255, 99, 71, ${opacity})`;
      }
    }
  }]
};
```

---

## 🧪 测试用例

```python
from django.test import TestCase
from apps.detection.models import DetectionTask
from datetime import date

class AnalyticsTest(TestCase):
    
    def setUp(self):
        # 创建测试数据
        for i in range(10):
            DetectionTask.objects.create(
                user=self.user,
                task_name=f'任务{i}',
                detection_type='image',
                status='completed',
                detection_count=5
            )
    
    def test_overview_statistics(self):
        """测试统计概览"""
        stats = get_overview_statistics()
        
        self.assertEqual(stats['total_tasks'], 10)
        self.assertEqual(stats['completed_tasks'], 10)
        self.assertEqual(stats['total_detections'], 50)
    
    def test_trends_calculation(self):
        """测试趋势计算"""
        from datetime import datetime, timedelta
        
        end_date = datetime.now()
        start_date = end_date - timedelta(days=7)
        
        trends = get_detection_trends(start_date, end_date)
        
        self.assertIn('labels', trends)
        self.assertIn('detections', trends)
```

---

## 📝 开发建议

### 1. 数据聚合优化

**使用物化视图或定时任务预计算：**

```python
from celery import shared_task

@shared_task
def update_daily_statistics():
    """每日统计任务（凌晨1点执行）"""
    from datetime import date, timedelta
    
    yesterday = date.today() - timedelta(days=1)
    
    # 计算昨日统计
    stats = calculate_daily_stats(yesterday)
    
    # 保存到统计表
    DailyStatistics.objects.create(
        date=yesterday,
        total_tasks=stats['tasks'],
        total_detections=stats['detections'],
        avg_processing_time=stats['avg_time']
    )
```

### 2. 缓存策略

```python
from django.core.cache import cache

def get_overview_statistics():
    """带缓存的统计概览"""
    
    cache_key = 'analytics:overview'
    cached_data = cache.get(cache_key)
    
    if cached_data:
        return cached_data
    
    # 计算统计数据
    stats = calculate_statistics()
    
    # 缓存5分钟
    cache.set(cache_key, stats, 300)
    
    return stats
```

### 3. 大数据量处理

```python
from django.db.models import Prefetch

def get_detailed_statistics():
    """优化大数据量查询"""
    
    # 使用 select_related 和 prefetch_related
    tasks = DetectionTask.objects.select_related(
        'user'
    ).prefetch_related(
        'videodectectionsegment_set'
    ).filter(
        status='completed'
    )
    
    # 使用 iterator() 处理大量数据
    for task in tasks.iterator(chunk_size=1000):
        process_task(task)
```

---

## 🔗 相关文档

- [数据库文档](../../docs/database/DATABASE.md)
- [API接口文档](../../docs/api/API_REFERENCE.md#数据分析模块)
- [代码规范](../../.github/CODING_STANDARDS.md)

---

## 📌 注意事项

1. ⚠️ 本模块目前处于规划阶段，核心功能待实现
2. ⚠️ 大数据量统计建议使用异步任务和缓存
3. ⚠️ 导出报表需要注意权限控制
4. ⚠️ 实时统计可能影响性能，建议使用缓存
5. ⚠️ 历史数据可考虑归档，避免数据库过大

---

## 🚀 TODO

- [ ] 实现统计概览API
- [ ] 实现趋势分析API
- [ ] 实现区域统计API
- [ ] 实现热力图数据API
- [ ] 实现报表导出功能
- [ ] 添加每日统计定时任务
- [ ] 创建 DailyStatistics 模型
- [ ] 添加缓存优化
- [ ] 编写单元测试
- [ ] 完善API文档

---

**模块维护者：** 开发团队  
**最后更新：** 2026年1月7日
