# 吸烟识别系统 - 项目任务规划

**项目名称:** 基于YOLOv8的吸烟识别系统  
**项目类型:** 全栈Web应用 (Django + Vue3)  
**规划日期:** 2026年1月7日  
**预计周期:** 23-32天

---

## 📦 模块架构设计

### 后端模块 (Django)

| 模块名称 | 功能描述 | 核心组件 |
|---------|---------|---------|
| 用户认证与权限模块 | JWT认证、用户管理、权限控制 | SimpleJWT、Custom Middleware |
| 核心检测服务模块 | 图片/视频/摄像头检测 | YOLOv8、PyTorch、OpenCV |
| 实时通信模块 | WebSocket实时推送 | Django Channels、Redis |
| 摄像头管理模块 | 摄像头配置、状态监控 | Camera CRUD、Device Management |
| 统计分析模块 | 检测统计、数据聚合 | Analytics Services |
| 文件存储模块 | 文件上传、存储管理 | File Upload、Storage Services |

### 前端模块 (Vue3)

| 模块名称 | 功能描述 | 核心库 |
|---------|---------|-------|
| 用户端界面 | 登录、检测、实时监控 | Vue Router、Pinia |
| 管理端界面 | 用户管理、任务管理、数据分析 | Element Plus、ECharts |
| 通用组件 | 文件上传、进度显示、图表 | Custom Components |

---

## 🎯 详细任务清单

### 第一阶段: 后端基础架构 (3-5天)

#### 任务1: 项目基础环境搭建 ✅ 已完成
- [x] 创建工作目录结构
- [x] Python环境配置 (3.9+)
- [ ] 虚拟环境创建 (需用户手动执行)
- [ ] MySQL数据库部署 (需用户手动执行)
- [ ] Redis部署 (可选, 需用户手动执行)
- [x] 依赖包列表准备

**输出物:** requirements.txt ✅, 环境配置文档 ✅ (.env.example, README.md)

---

#### 任务2: Django项目初始化与配置 ✅ 已完成
- [x] 创建Django项目
- [x] 创建应用 (auth, detection, camera, analytics, common)
- [x] 安装核心依赖:
  - djangorestframework
  - djangorestframework-simplejwt
  - django-channels
  - django-cors-headers
  - django-celery-beat (可选)
  - Pillow
  - opencv-python
  - torch
  - ultralytics
- [x] settings.py配置 (CORS, 静态文件, 媒体文件, Channels)
- [x] 基础URL路由配置
- [x] 日志系统配置

**输出物:** Django项目框架 ✅, settings.py ✅, asgi.py ✅, 路由配置 ✅

---

#### 任务3: 数据库设计与模型创建
数据模型:
- `User` - 用户表
  - id, username, password, email, phone, avatar, nickname, address, gender, bio, company, status, user_type, last_login_ip, created_at, updated_at
- `DetectionTask` - 检测任务表
  - id, user_id, task_name, detection_type, status, input_file, input_file_name, input_file_size, output_file, output_file_name, detection_count, confidence_threshold, processing_time, error_message, created_at, started_at, completed_at
- `CameraConfig` - 摄像头配置表
  - id, name, location, area, camera_url, video_file, camera_index, is_active, is_online, confidence_threshold, description, created_at, updated_at
- `VideoDetectionSegment` - 视频分段统计表
  - id, task_id, segment_index, start_time, end_time, detection_count, frame_count, confidence_avg

任务:
- [ ] 创建User模型 (继承Django User)
- [ ] 创建DetectionTask模型
- [ ] 创建CameraConfig模型
- [ ] 创建VideoDetectionSegment模型
- [ ] 数据库迁移
- [ ] 创建Admin后台管理

**输出物:** models.py, migration文件

---

#### 任务4: 用户认证与JWT模块开发
- [ ] JWT配置 (access_token, refresh_token)
- [ ] 登录接口 (POST /api/auth/login)
- [ ] 注册接口 (POST /api/auth/register)
- [ ] 刷新token接口 (POST /api/auth/refresh)
- [ ] 登出接口 (POST /api/auth/logout)
- [ ] 用户信息接口 (GET /api/auth/profile)
- [ ] 用户信息更新接口 (PUT /api/auth/profile)
- [ ] 密码修改接口 (PUT /api/auth/change-password)
- [ ] 用户列表接口 (GET /api/users) - 管理员
- [ ] 用户增删改接口 (POST/PUT/DELETE /api/users/<id>) - 管理员
- [ ] 密码加密与验证
- [ ] 权限装饰器与中间件

**输出物:** auth模块代码, JWT配置, 认证接口

---

#### 任务5: 文件上传与存储模块
- [ ] 图片上传接口 (POST /api/files/upload/image)
- [ ] 视频上传接口 (POST /api/files/upload/video)
- [ ] 头像上传接口 (POST /api/files/upload/avatar)
- [ ] 文件下载接口 (GET /api/files/download/<id>)
- [ ] 文件删除接口 (DELETE /api/files/<id>)
- [ ] 文件存储路径管理
- [ ] 上传进度跟踪
- [ ] 文件大小校验
- [ ] 文件类型校验

**输出物:** 文件上传接口, 存储服务

---

#### 任务6: YOLOv8检测服务封装
- [ ] 下载/加载YOLOv8预训练模型
- [ ] YOLODetector类封装
  - 模型加载
  - 图片推理方法
  - 视频逐帧推理方法
  - 摄像头流推理方法
  - 置信度阈值过滤
  - NMS处理
- [ ] 模型缓存管理
- [ ] GPU支持配置
- [ ] 推理结果标准化

**输出物:** detector.py, YOLOv8服务类

---

### 第二阶段: 核心检测功能 (5-7天)

#### 任务7: 图片检测API开发
- [ ] 图片上传处理
- [ ] 创建检测任务记录
- [ ] YOLOv8推理
- [ ] 结果标注 (绘制检测框)
- [ ] 结果保存
- [ ] 检测结果返回 (GET /api/detection/image/<id>)
- [ ] 检测统计计算
- [ ] 错误处理与日志

**输出物:** 图片检测接口, 检测服务

---

#### 任务8: 视频检测API开发
- [ ] 视频上传处理
- [ ] 创建检测任务记录
- [ ] 视频解析 (获取帧数、分辨率、FPS)
- [ ] 逐帧检测处理
- [ ] 分段统计生成 (每10秒或每N帧)
- [ ] 结果视频生成 (含检测框)
- [ ] 检测结果返回 (GET /api/detection/video/<id>)
- [ ] 视频流式处理优化
- [ ] 错误处理与恢复

**输出物:** 视频检测接口, 视频处理服务

---

#### 任务9: Django Channels WebSocket配置
- [ ] 安装 django-channels, daphne
- [ ] asgi.py配置
- [ ] Channels路由配置
- [ ] Redis后端配置 (可选, 用于多进程)
- [ ] WebSocket测试

**输出物:** asgi.py, routing.py, channels配置

---

#### 任务10: 实时检测推送功能
- [ ] WebSocket Consumer开发
  - 连接管理
  - 房间分组管理 (按task_id分组)
  - 消息推送格式定义
- [ ] 检测进度推送
  - 开始检测信号
  - 当前进度百分比
  - 处理帧数/总帧数
  - 估计剩余时间
- [ ] 关键帧推送
  - 检测到目标的帧
  - 帧图像Base64编码
  - 检测框坐标
  - 置信度值
- [ ] 统计信息实时更新
  - 当前检测数量
  - 平均置信度
  - 最高置信度
- [ ] 检测完成信号
- [ ] 错误信息推送

**输出物:** Consumer类, WebSocket推送服务

---

### 第三阶段: 摄像头与统计 (3-4天)

#### 任务11: 摄像头管理CRUD接口
- [ ] 创建摄像头 (POST /api/cameras)
- [ ] 获取摄像头列表 (GET /api/cameras)
- [ ] 获取摄像头详情 (GET /api/cameras/<id>)
- [ ] 更新摄像头 (PUT /api/cameras/<id>)
- [ ] 删除摄像头 (DELETE /api/cameras/<id>)
- [ ] 激活/禁用摄像头 (PATCH /api/cameras/<id>/toggle-active)
- [ ] 在线/离线状态管理 (PATCH /api/cameras/<id>/toggle-online)
- [ ] 批量操作接口 (POST /api/cameras/batch-operation)
- [ ] 摄像头连接测试接口 (POST /api/cameras/<id>/test-connection)
- [ ] 摄像头状态刷新 (POST /api/cameras/<id>/refresh-status)

**输出物:** Camera CRUD接口

---

#### 任务12: 实时摄像头检测功能
- [ ] 摄像头流读取 (支持RTSP/HTTP/本地视频文件)
- [ ] 持续推理逻辑
  - 从摄像头/视频文件读取帧
  - YOLOv8推理
  - 置信度过滤
  - 异常帧检测
- [ ] WebSocket实时推送
  - 当前帧图像
  - 检测框信息
  - 检测统计
  - 帧率信息
- [ ] 任务启动接口 (POST /api/cameras/<id>/start-detection)
- [ ] 任务停止接口 (POST /api/cameras/<id>/stop-detection)
- [ ] 检测状态查询接口 (GET /api/cameras/<id>/detection-status)
- [ ] 线程/进程管理
- [ ] 错误恢复与重连机制

**输出物:** 实时检测服务, 摄像头读取和推理逻辑

---

#### 任务13: 统计分析接口开发
- [ ] 任务统计接口 (GET /api/analytics/tasks)
  - 总任务数
  - 各状态任务数
  - 平均检测数
  - 平均处理时间
- [ ] 分段统计接口 (GET /api/analytics/segments/<task_id>)
  - 时间分布
  - 检测数分布
  - 置信度分布
- [ ] 用户统计接口 (GET /api/analytics/users)
  - 用户数量
  - 活跃用户
  - 检测数排行
- [ ] 摄像头统计接口 (GET /api/analytics/cameras)
  - 摄像头总数
  - 在线摄像头数
  - 检测累计数
- [ ] 时间维度聚合 (日/周/月)
- [ ] 数据导出接口 (CSV/Excel)

**输出物:** 统计分析接口, 数据聚合服务

---

### 第四阶段: 前端用户端开发 (5-7天)

#### 任务14: Vue3项目初始化
- [ ] 使用Vite创建Vue3项目
- [ ] TypeScript配置
- [ ] Element Plus安装与配置
- [ ] ECharts安装
- [ ] Axios库安装
- [ ] 项目目录结构规划:
  ```
  src/
  ├── api/           (API请求封装)
  ├── components/    (通用组件)
  ├── stores/        (Pinia状态管理)
  ├── views/         (页面)
  ├── router/        (路由配置)
  ├── utils/         (工具函数)
  ├── types/         (TypeScript类型)
  └── App.vue
  ```
- [ ] 基础样式配置

**输出物:** Vue3项目框架

---

#### 任务15: 前端路由与状态管理配置
- [ ] Vue Router配置
  - 用户端路由 (login, home, detect, camera, profile)
  - 管理端路由 (users, tasks, cameras, analytics)
  - 路由懒加载
- [ ] 权限路由守卫
  - 登录校验
  - Token过期处理
  - 权限检查
- [ ] Pinia状态管理
  - auth store (用户信息, token)
  - detection store (检测任务)
  - camera store (摄像头配置)
  - ui store (全局UI状态)
- [ ] Axios拦截器配置
  - 请求拦截 (添加token)
  - 响应拦截 (错误处理)
  - Token刷新逻辑

**输出物:** 路由配置, Pinia store, Axios配置

---

#### 任务16: 登录注册页面开发
- [ ] 登录页面
  - 账户输入框
  - 密码输入框
  - 记住密码复选框
  - 登录按钮
  - 表单校验
  - 错误提示
  - 注册链接
- [ ] 注册页面
  - 用户名输入
  - 密码输入与确认
  - 邮箱输入
  - 表单校验
  - 密码强度提示
  - 注册按钮
  - 登录链接
- [ ] JWT Token存储 (localStorage/sessionStorage)
- [ ] 自动登录逻辑
- [ ] 登出功能

**输出物:** 登录注册页面

---

#### 任务17: 用户个人中心页面
- [ ] 个人信息展示
  - 头像展示与修改
  - 用户名
  - 邮箱
  - 手机号
  - 昵称
  - 性别
  - 地址
  - 个人介绍
- [ ] 资料修改表单
  - 各字段编辑
  - 保存/取消按钮
  - 表单校验
  - 修改成功提示
- [ ] 头像上传
  - 头像裁剪
  - 上传进度显示
  - 预览效果
- [ ] 密码修改
  - 当前密码输入
  - 新密码输入与确认
  - 密码强度提示

**输出物:** 用户中心页面

---

#### 任务18: 图片视频检测页面
- [ ] 上传区域 (支持拖拽)
  - 图片支持格式: jpg, png, jpeg
  - 视频支持格式: mp4, avi, mov
  - 文件大小限制显示
- [ ] 检测进度显示
  - 进度条
  - 当前进度百分比
  - 处理帧数/总帧数
  - 估计剩余时间
- [ ] 关键帧展示
  - 实时关键帧显示
  - 检测框高亮
  - 置信度标签
  - 缩放功能
- [ ] 检测统计信息
  - 检测总数
  - 平均置信度
  - 处理时间
- [ ] 结果下载
  - 结果图片/视频下载
  - 检测报告导出

**输出物:** 检测页面

---

#### 任务19: 实时检测展示页面
- [ ] 摄像头选择器
  - 摄像头列表
  - 摄像头状态显示
  - 摄像头选择
- [ ] 实时视频流显示
  - WebSocket连接管理
  - 实时图像显示
  - 检测框标注
  - 置信度标签
- [ ] 检测统计信息
  - 实时检测数
  - 平均置信度
  - 帧率显示
  - 在线状态
- [ ] 操作控制
  - 启动/停止检测按钮
  - 刷新状态按钮
  - 截图功能
- [ ] 异常告警提示
  - 实时告警提示
  - 异常帧高亮

**输出物:** 实时检测页面

---

### 第五阶段: 管理端开发 (4-5天)

#### 任务20: 管理端-用户管理页面
- [ ] 用户列表表格
  - 用户ID
  - 用户名
  - 邮箱
  - 手机号
  - 用户类型 (user/admin)
  - 状态 (正常/禁用)
  - 最后登录时间
  - 操作按钮
- [ ] 搜索与筛选
  - 按用户名搜索
  - 按状态筛选
  - 按用户类型筛选
  - 日期范围筛选
- [ ] 分页显示
- [ ] 添加用户
  - 用户名输入
  - 密码输入
  - 邮箱输入
  - 用户类型选择
  - 表单校验
- [ ] 编辑用户
  - 各字段编辑
  - 状态修改
  - 类型修改
- [ ] 删除用户
  - 二次确认
  - 删除提示
- [ ] 批量操作
  - 批量启用/禁用
  - 批量删除

**输出物:** 用户管理页面

---

#### 任务21: 管理端-检测任务管理页面
- [ ] 任务列表表格
  - 任务ID
  - 用户名
  - 任务名称
  - 检测类型 (image/video)
  - 状态 (pending/processing/completed/failed)
  - 检测数量
  - 处理时间
  - 创建时间
  - 操作按钮
- [ ] 搜索与筛选
  - 按任务名搜索
  - 按用户名搜索
  - 按状态筛选
  - 按时间范围筛选
- [ ] 分页显示
- [ ] 任务详情查看
  - 基本信息
  - 输入文件信息
  - 输出文件信息
  - 统计数据
  - 分段统计图表 (视频)
- [ ] 下载结果
  - 下载结果文件
  - 下载检测报告
- [ ] 删除任务
  - 二次确认
  - 删除关联文件

**输出物:** 任务管理页面

---

#### 任务22: 管理端-摄像头管理页面
- [ ] 摄像头列表表格
  - 摄像头ID
  - 摄像头名称
  - 位置
  - 区域
  - 状态 (激活/禁用, 在线/离线)
  - 检测累计数
  - 最后更新时间
  - 操作按钮
- [ ] 搜索与筛选
  - 按名称搜索
  - 按位置搜索
  - 按区域筛选
  - 按状态筛选
- [ ] 添加摄像头
  - 名称输入
  - 位置输入
  - 区域选择
  - URL或本地视频文件选择
  - 摄像头索引 (本地摄像头)
  - 置信度阈值设置
  - 描述输入
  - 表单校验
- [ ] 编辑摄像头
  - 各字段编辑
  - 阈值调整
- [ ] 激活/禁用摄像头
  - 状态切换按钮
  - 实时状态显示
- [ ] 在线/离线管理
  - 手动刷新状态
  - 自动健康检查
- [ ] 启停检测
  - 启动实时检测按钮
  - 停止检测按钮
  - 检测状态显示
- [ ] 批量操作
  - 批量激活/禁用
  - 批量删除
- [ ] 删除摄像头
  - 二次确认
  - 删除提示

**输出物:** 摄像头管理页面

---

#### 任务23: 管理端-统计分析页面
- [ ] 统计概览卡片
  - 总任务数
  - 今日任务数
  - 总检测数
  - 平均处理时间
  - 在线摄像头数
  - 活跃用户数
- [ ] 任务统计图表
  - 任务数趋势 (折线图)
  - 任务状态分布 (饼图)
  - 检测数分布 (柱状图)
  - 处理时间分布 (柱状图)
- [ ] 用户统计图表
  - 用户增长趋势 (折线图)
  - 活跃用户排行 (表格)
  - 用户检测次数排行 (表格)
- [ ] 摄像头统计图表
  - 摄像头在线率 (仪表盘)
  - 摄像头检测数排行 (表格)
  - 摄像头异常告警统计 (饼图)
- [ ] 时间维度选择
  - 日视图
  - 周视图
  - 月视图
- [ ] 数据导出
  - 导出为CSV
  - 导出为Excel
  - 导出为PDF

**输出物:** 统计分析页面

---

### 第六阶段: 测试与优化 (3-4天)

#### 任务24: 前后端联调与测试
- [ ] API接口联调
  - 逐个测试所有API接口
  - 验证请求/响应格式
  - 错误处理验证
- [ ] 功能测试
  - 用户认证流程
  - 文件上传流程
  - 图片检测流程
  - 视频检测流程
  - 实时检测流程
  - 用户管理功能
  - 摄像头管理功能
  - 统计分析功能
- [ ] WebSocket连接测试
  - 连接建立/断开
  - 消息推送
  - 房间管理
  - 错误恢复
- [ ] 边界条件测试
  - 大文件上传
  - 长时间运行
  - 并发请求
  - 网络中断恢复
- [ ] 用户体验优化
  - 加载速度优化
  - 交互流畅性
  - 错误提示完善
  - 操作引导
- [ ] Bug修复与完善
  - 收集反馈
  - 修复已知问题
  - 完善细节

**输出物:** 测试报告, 优化文档

---

#### 任务25: 性能优化与部署准备
- [ ] 后端优化
  - 数据库查询优化 (索引、缓存)
  - API响应速度优化
  - 模型推理优化 (GPU、量化、蒸馏)
  - 内存泄漏排查
  - 并发处理优化
- [ ] 前端优化
  - 代码分割 (code splitting)
  - 组件懒加载
  - 静态资源压缩 (gzip)
  - 图片优化
  - 浏览器缓存配置
  - 首屏加载优化
- [ ] 部署准备
  - Docker容器化
    - Dockerfile编写
    - docker-compose配置
    - 多容器编排
  - 数据库迁移脚本
  - 环境变量配置
  - SSL/TLS证书配置 (可选)
  - 监控与日志系统
- [ ] 文档编写
  - API文档 (Swagger/OpenAPI)
  - 部署指南
  - 使用指南
  - 故障排查指南

**输出物:** 优化文档, Docker配置, 部署指南

---

## 📊 关键技术指标

| 指标 | 目标值 |
|-----|-------|
| API响应时间 | < 500ms |
| 图片检测速度 | < 2s |
| 视频检测帧率 | >= 25fps |
| 模型准确率 (mAP) | >= 90% |
| 系统可用性 | >= 99.5% |
| 前端首屏加载 | < 3s |

---

## 🛠️ 技术栈完整列表

### 后端
- **框架:** Django 4.x, Django REST Framework
- **认证:** djangorestframework-simplejwt
- **实时通信:** Django Channels, daphne
- **数据库:** MySQL 8.0+
- **缓存/消息队列:** Redis 6.0+
- **异步任务:** Celery (可选)
- **AI/ML:** PyTorch, Ultralytics YOLOv8, OpenCV
- **日志:** Python logging
- **文件存储:** Django File Storage

### 前端
- **框架:** Vue 3
- **语言:** TypeScript
- **构建工具:** Vite
- **UI组件库:** Element Plus
- **状态管理:** Pinia
- **路由:** Vue Router 4
- **HTTP客户端:** Axios
- **数据可视化:** ECharts
- **实时通信:** Socket.IO (WebSocket)

---

## 📝 项目管理指南

### 开发规范
1. **代码风格:** 遵循PEP8 (Python), Prettier (JavaScript)
2. **Git提交:** 使用Conventional Commits规范
3. **分支管理:** main(生产), develop(开发), feature/* (特性)
4. **代码审查:** 所有PR需要至少1人审查
5. **测试覆盖:** 关键模块>=80%覆盖率

### 沟通机制
- 日报: 每日工作进度
- 周会: 周进度评审
- 问题上报: GitHub Issues
- 代码评论: GitHub Reviews

### 风险管理
- **风险1:** 模型准确率不达预期
  - 缓解: 进行模型微调、数据增强
- **风险2:** 实时检测延迟高
  - 缓解: 使用模型量化、GPU加速、帧跳过
- **风险3:** 大文件上传超时
  - 缓解: 实现分片上传、断点续传

---

## 📅 周期规划表

| 阶段 | 任务 | 预计天数 | 完成日期 |
|-----|------|---------|---------|
| 第一 | 1-6 | 3-5 | |
| 第二 | 7-10 | 5-7 | |
| 第三 | 11-13 | 3-4 | |
| 第四 | 14-19 | 5-7 | |
| 第五 | 20-23 | 4-5 | |
| 第六 | 24-25 | 3-4 | |
| **总计** | | **23-32天** | |

---

## ✅ 任务状态追踪

所有任务状态将在本文档中持续更新:
- ⬜ 未开始 (Not Started)
- 🟨 进行中 (In Progress)
- ✅ 已完成 (Completed)
- ⚠️ 阻塞 (Blocked)

---

**最后更新时间:** 2026年1月7日  
**负责人:** AI开发助手  
**审核人:** 项目经理
