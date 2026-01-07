# 数据库文档

**生成时间：** 2026年01月07日 23:03:26

## 概述

本文档包含吸烟识别系统的所有数据库表结构定义，包括字段说明、约束和索引信息。
所有字段都包含中文注释，便于开发和维护。

⚠️ **重要提示：**
- 任何数据库模型变更必须更新此文档
- AI助手在进行数据库操作前必须先阅读此文档
- 字段命名遵循snake_case规范
- 表名使用复数形式

---

## 数据库表列表

### authentication 模块

- [User](#user) - users

### camera 模块

- [CameraConfig](#cameraconfig) - camera_configs
- [CameraDetectionSession](#cameradetectionsession) - camera_detection_sessions

### detection 模块

- [DetectionTask](#detectiontask) - detection_tasks
- [VideoDetectionSegment](#videodetectionsegment) - video_detection_segments

---

## 数据表详细定义

## AUTHENTICATION 模块

### User

**数据库表名：** `users`

**模型说明：** Custom User model extending Django's AbstractUser.

Adds additional fields for user profile and status management.

#### 字段信息

| 字段名 | 类型 | 中文名称 | 必填 | 唯一 | 默认值 | 说明 |
|--------|------|----------|------|------|--------|------|
| id | BigAutoField | ID |  | ✓ | - | - |
| password | CharField | 密码 | ✓ |  | - | 最大长度: 128 |
| last_login | DateTimeField | 上次登录 |  |  | - | - |
| is_superuser | BooleanField | 超级用户状态 | ✓ |  | False | 指明该用户缺省拥有所有权限。 |
| username | CharField | 用户名 | ✓ | ✓ | - | 必填；长度为150个字符或以下；只能包含字母、数字、特殊字符“@”、“.”、“-”和“_”。 | 最大长度: 150 |
| first_name | CharField | 名字 |  |  | - | 最大长度: 150 |
| last_name | CharField | 姓氏 |  |  | - | 最大长度: 150 |
| email | CharField | 电子邮件地址 |  |  | - | 最大长度: 254 |
| is_staff | BooleanField | 工作人员状态 | ✓ |  | False | 指明用户是否可以登录到这个管理站点。 |
| is_active | BooleanField | 有效 | ✓ |  | True | 指明用户是否被认为是活跃的。以反选代替删除帐号。 |
| date_joined | DateTimeField | 加入日期 | ✓ |  | now() | - |
| phone | CharField | Phone Number |  |  | - | 最大长度: 11 |
| avatar | FileField | Avatar |  |  | - | 最大长度: 100 |
| nickname | CharField | Nickname |  |  | - | 最大长度: 50 |
| address | CharField | Address |  |  | - | 最大长度: 200 |
| gender | CharField | Gender |  |  | - | 最大长度: 10 | 可选值: male=Male, female=Female, other=Other |
| bio | TextField | Bio |  |  | - | - |
| company | CharField | Company |  |  | - | 最大长度: 100 |
| status | CharField | Status | ✓ |  | 0 | 最大长度: 1 | 可选值: 0=Active, 1=Disabled |
| user_type | CharField | User Type | ✓ |  | user | 最大长度: 10 | 可选值: user=User, admin=Admin |
| last_login_ip | GenericIPAddressField | Last Login IP |  |  | - | 最大长度: 39 |
| created_at | DateTimeField | Created At |  |  | - | - |
| updated_at | DateTimeField | Updated At |  |  | - | - |

#### 模型方法

- **adelete()**: 无描述
- **arefresh_from_db()**: 无描述
- **asave()**: 无描述
- **check_password()**: Return a boolean of whether the raw_password was correct. Handles
hashing formats behind the scenes.
- **clean_fields()**: Clean all fields and raise a ValidationError containing a dict
of all validation errors if any occur.
- **date_error_message()**: 无描述
- **email_user()**: Send an email to this user.
- **full_clean()**: Call clean_fields(), clean(), validate_unique(), and
validate_constraints() on the model. Raise a ValidationError for any
errors that occur.
- **get_all_permissions()**: 无描述
- **get_constraints()**: 无描述
- **get_deferred_fields()**: Return a set containing names of deferred fields for this instance.
- **get_full_name()**: Return the first_name plus the last_name, with a space in between.
- **get_gender_display()**: 无描述
- **get_group_permissions()**: Return a list of permission strings that this user has through their
groups. Query all available auth backends. If an object is passed in,
return only permissions matching this object.
- **get_next_by_created_at()**: 无描述
- **get_next_by_date_joined()**: 无描述
- **get_next_by_updated_at()**: 无描述
- **get_previous_by_created_at()**: 无描述
- **get_previous_by_date_joined()**: 无描述
- **get_previous_by_updated_at()**: 无描述
- **get_session_auth_fallback_hash()**: 无描述
- **get_session_auth_hash()**: Return an HMAC of the password field.
- **get_short_name()**: Return the short name for the user.
- **get_status_display()**: 无描述
- **get_user_permissions()**: Return a list of permission strings that this user has directly.
Query all available auth backends. If an object is passed in,
return only permissions matching this object.
- **get_user_type_display()**: 无描述
- **get_username()**: Return the username for this User.
- **has_module_perms()**: Return True if the user has any permissions in the given app label.
Use similar logic as has_perm(), above.
- **has_perm()**: Return True if the user has the specified permission. Query all
available auth backends, but return immediately if any backend returns
True. Thus, a user who has permission from a single auth backend is
assumed to have permission in general. If an object is provided, check
permissions for that object.
- **has_perms()**: Return True if the user has each of the specified permissions. If
object is passed, check if the user has all required perms for it.
- **has_usable_password()**: Return False if set_unusable_password() has been called for this user.
- **natural_key()**: 无描述
- **prepare_database_save()**: 无描述
- **refresh_from_db()**: Reload field values from the database.

By default, the reloading happens from the database this instance was
loaded from, or by the read router if this instance wasn't loaded from
any database. The using parameter will override the default.

Fields can be used to specify which fields to reload. The fields
should be an iterable of field attnames. If fields is None, then
all non-deferred fields are reloaded.

When accessing deferred fields of an instance, the deferred loading
of the field will call this method.
- **save_base()**: Handle the parts of saving which should be done only once per save,
yet need to be done in raw saves, too. This includes some sanity
checks and signal sending.

The 'raw' argument is telling save_base not to save any parent
models and not to do any changes to the values before save. This
is used by fixture loading.
- **serializable_value()**: Return the value of the field name for this instance. If the field is
a foreign key, return the id value instead of the object. If there's
no Field object with this name on the model, return the model
attribute's value.

Used to serialize a field's value (in the serializer, or form output,
for example). Normally, you would just access the attribute directly
and not use this method.
- **set_password()**: 无描述
- **set_unusable_password()**: 无描述
- **unique_error_message()**: 无描述
- **validate_constraints()**: 无描述

---

## CAMERA 模块

### CameraConfig

**数据库表名：** `camera_configs`

**模型说明：** Camera configuration model for managing camera devices.

#### 字段信息

| 字段名 | 类型 | 中文名称 | 必填 | 唯一 | 默认值 | 说明 |
|--------|------|----------|------|------|--------|------|
| id | BigAutoField | ID |  | ✓ | - | - |
| name | CharField | Camera Name | ✓ |  | - | 最大长度: 255 |
| location | CharField | Location | ✓ |  | - | 最大长度: 255 |
| area | CharField | Monitoring Area | ✓ |  | office | 最大长度: 100 | 可选值: office=Office Area, lobby=Lobby, entrance=Entrance, stairway=Stairway, parking=Parking Lot, outdoor=Outdoor, other=Other |
| camera_url | CharField | Camera URL (RTSP/HTTP) |  |  | - | 最大长度: 255 |
| video_file | FileField | Video File |  |  | - | 最大长度: 100 |
| camera_index | IntegerField | Camera Index (Local) |  |  | - | - |
| is_active | BooleanField | Is Active | ✓ |  | True | - |
| is_online | BooleanField | Is Online | ✓ |  | True | - |
| confidence_threshold | FloatField | Confidence Threshold | ✓ |  | 0.5 | - |
| total_detection_count | IntegerField | Total Detection Count | ✓ |  | 0 | - |
| last_detection_time | DateTimeField | Last Detection Time |  |  | - | - |
| description | TextField | Description |  |  | - | - |
| created_at | DateTimeField | Created At |  |  | - | - |
| updated_at | DateTimeField | Updated At |  |  | - | - |

#### 模型方法

- **adelete()**: 无描述
- **arefresh_from_db()**: 无描述
- **asave()**: 无描述
- **clean_fields()**: Clean all fields and raise a ValidationError containing a dict
of all validation errors if any occur.
- **date_error_message()**: 无描述
- **full_clean()**: Call clean_fields(), clean(), validate_unique(), and
validate_constraints() on the model. Raise a ValidationError for any
errors that occur.
- **get_area_display()**: 无描述
- **get_constraints()**: 无描述
- **get_deferred_fields()**: Return a set containing names of deferred fields for this instance.
- **get_next_by_created_at()**: 无描述
- **get_next_by_updated_at()**: 无描述
- **get_previous_by_created_at()**: 无描述
- **get_previous_by_updated_at()**: 无描述
- **prepare_database_save()**: 无描述
- **refresh_from_db()**: Reload field values from the database.

By default, the reloading happens from the database this instance was
loaded from, or by the read router if this instance wasn't loaded from
any database. The using parameter will override the default.

Fields can be used to specify which fields to reload. The fields
should be an iterable of field attnames. If fields is None, then
all non-deferred fields are reloaded.

When accessing deferred fields of an instance, the deferred loading
of the field will call this method.
- **save_base()**: Handle the parts of saving which should be done only once per save,
yet need to be done in raw saves, too. This includes some sanity
checks and signal sending.

The 'raw' argument is telling save_base not to save any parent
models and not to do any changes to the values before save. This
is used by fixture loading.
- **serializable_value()**: Return the value of the field name for this instance. If the field is
a foreign key, return the id value instead of the object. If there's
no Field object with this name on the model, return the model
attribute's value.

Used to serialize a field's value (in the serializer, or form output,
for example). Normally, you would just access the attribute directly
and not use this method.
- **unique_error_message()**: 无描述
- **validate_constraints()**: 无描述

---

### CameraDetectionSession

**数据库表名：** `camera_detection_sessions`

**模型说明：** Camera detection session model for tracking real-time detection sessions.

#### 字段信息

| 字段名 | 类型 | 中文名称 | 必填 | 唯一 | 默认值 | 说明 |
|--------|------|----------|------|------|--------|------|
| id | BigAutoField | ID |  | ✓ | - | - |
| camera | ForeignKey | Camera | ✓ |  | - | 关联: CameraConfig | 删除策略: CASCADE |
| status | CharField | Status | ✓ |  | running | 最大长度: 20 | 可选值: running=Running, stopped=Stopped, error=Error |
| detection_count | IntegerField | Detection Count | ✓ |  | 0 | - |
| frame_count | IntegerField | Frame Count | ✓ |  | 0 | - |
| avg_confidence | FloatField | Average Confidence | ✓ |  | 0 | - |
| avg_fps | FloatField | Average FPS | ✓ |  | 0 | - |
| error_message | TextField | Error Message |  |  | - | - |
| started_at | DateTimeField | Started At |  |  | - | - |
| ended_at | DateTimeField | Ended At |  |  | - | - |

#### 模型方法

- **adelete()**: 无描述
- **arefresh_from_db()**: 无描述
- **asave()**: 无描述
- **clean_fields()**: Clean all fields and raise a ValidationError containing a dict
of all validation errors if any occur.
- **date_error_message()**: 无描述
- **full_clean()**: Call clean_fields(), clean(), validate_unique(), and
validate_constraints() on the model. Raise a ValidationError for any
errors that occur.
- **get_constraints()**: 无描述
- **get_deferred_fields()**: Return a set containing names of deferred fields for this instance.
- **get_next_by_started_at()**: 无描述
- **get_previous_by_started_at()**: 无描述
- **get_status_display()**: 无描述
- **prepare_database_save()**: 无描述
- **refresh_from_db()**: Reload field values from the database.

By default, the reloading happens from the database this instance was
loaded from, or by the read router if this instance wasn't loaded from
any database. The using parameter will override the default.

Fields can be used to specify which fields to reload. The fields
should be an iterable of field attnames. If fields is None, then
all non-deferred fields are reloaded.

When accessing deferred fields of an instance, the deferred loading
of the field will call this method.
- **save_base()**: Handle the parts of saving which should be done only once per save,
yet need to be done in raw saves, too. This includes some sanity
checks and signal sending.

The 'raw' argument is telling save_base not to save any parent
models and not to do any changes to the values before save. This
is used by fixture loading.
- **serializable_value()**: Return the value of the field name for this instance. If the field is
a foreign key, return the id value instead of the object. If there's
no Field object with this name on the model, return the model
attribute's value.

Used to serialize a field's value (in the serializer, or form output,
for example). Normally, you would just access the attribute directly
and not use this method.
- **unique_error_message()**: 无描述
- **validate_constraints()**: 无描述

---

## DETECTION 模块

### DetectionTask

**数据库表名：** `detection_tasks`

**模型说明：** Detection task model for storing image/video detection tasks.

#### 字段信息

| 字段名 | 类型 | 中文名称 | 必填 | 唯一 | 默认值 | 说明 |
|--------|------|----------|------|------|--------|------|
| id | BigAutoField | ID |  | ✓ | - | - |
| user | ForeignKey | User | ✓ |  | - | 关联: User | 删除策略: CASCADE |
| task_name | CharField | Task Name | ✓ |  | - | 最大长度: 255 |
| detection_type | CharField | Detection Type | ✓ |  | - | 最大长度: 20 | 可选值: image=Image, video=Video, camera=Camera |
| status | CharField | Status | ✓ |  | pending | 最大长度: 20 | 可选值: pending=Pending, processing=Processing, completed=Completed, failed=Failed, cancelled=Cancelled |
| input_file | FileField | Input File |  |  | - | 最大长度: 100 |
| input_file_name | CharField | Input File Name |  |  | - | 最大长度: 255 |
| input_file_size | BigIntegerField | Input File Size (bytes) |  |  | - | - |
| output_file | FileField | Output File |  |  | - | 最大长度: 100 |
| output_file_name | CharField | Output File Name |  |  | - | 最大长度: 255 |
| confidence_threshold | FloatField | Confidence Threshold | ✓ |  | 0.5 | - |
| detection_count | IntegerField | Detection Count | ✓ |  | 0 | - |
| total_frames | IntegerField | Total Frames | ✓ |  | 0 | - |
| processed_frames | IntegerField | Processed Frames | ✓ |  | 0 | - |
| processing_time | FloatField | Processing Time (seconds) |  |  | - | - |
| error_message | TextField | Error Message |  |  | - | - |
| extra_data | JSONField | Extra Data |  |  | - | - |
| created_at | DateTimeField | Created At |  |  | - | - |
| started_at | DateTimeField | Started At |  |  | - | - |
| completed_at | DateTimeField | Completed At |  |  | - | - |

#### 索引

- **detection_t_user_id_06017d_idx**: user, status
- **detection_t_detecti_ff883e_idx**: detection_type, status
- **detection_t_created_882958_idx**: created_at

#### 模型方法

- **adelete()**: 无描述
- **arefresh_from_db()**: 无描述
- **asave()**: 无描述
- **clean_fields()**: Clean all fields and raise a ValidationError containing a dict
of all validation errors if any occur.
- **date_error_message()**: 无描述
- **full_clean()**: Call clean_fields(), clean(), validate_unique(), and
validate_constraints() on the model. Raise a ValidationError for any
errors that occur.
- **get_constraints()**: 无描述
- **get_deferred_fields()**: Return a set containing names of deferred fields for this instance.
- **get_detection_type_display()**: 无描述
- **get_next_by_created_at()**: 无描述
- **get_previous_by_created_at()**: 无描述
- **get_status_display()**: 无描述
- **prepare_database_save()**: 无描述
- **refresh_from_db()**: Reload field values from the database.

By default, the reloading happens from the database this instance was
loaded from, or by the read router if this instance wasn't loaded from
any database. The using parameter will override the default.

Fields can be used to specify which fields to reload. The fields
should be an iterable of field attnames. If fields is None, then
all non-deferred fields are reloaded.

When accessing deferred fields of an instance, the deferred loading
of the field will call this method.
- **save_base()**: Handle the parts of saving which should be done only once per save,
yet need to be done in raw saves, too. This includes some sanity
checks and signal sending.

The 'raw' argument is telling save_base not to save any parent
models and not to do any changes to the values before save. This
is used by fixture loading.
- **serializable_value()**: Return the value of the field name for this instance. If the field is
a foreign key, return the id value instead of the object. If there's
no Field object with this name on the model, return the model
attribute's value.

Used to serialize a field's value (in the serializer, or form output,
for example). Normally, you would just access the attribute directly
and not use this method.
- **unique_error_message()**: 无描述
- **validate_constraints()**: 无描述

---

### VideoDetectionSegment

**数据库表名：** `video_detection_segments`

**模型说明：** Video detection segment model for storing segment-wise detection statistics.

#### 字段信息

| 字段名 | 类型 | 中文名称 | 必填 | 唯一 | 默认值 | 说明 |
|--------|------|----------|------|------|--------|------|
| id | BigAutoField | ID |  | ✓ | - | - |
| task | ForeignKey | Detection Task | ✓ |  | - | 关联: DetectionTask | 删除策略: CASCADE |
| segment_index | IntegerField | Segment Index | ✓ |  | - | - |
| start_time | FloatField | Start Time (seconds) | ✓ |  | - | - |
| end_time | FloatField | End Time (seconds) | ✓ |  | - | - |
| detection_count | IntegerField | Detection Count | ✓ |  | 0 | - |
| frame_count | IntegerField | Frame Count | ✓ |  | 0 | - |
| confidence_avg | FloatField | Average Confidence | ✓ |  | 0 | - |
| confidence_max | FloatField | Max Confidence | ✓ |  | 0 | - |
| confidence_min | FloatField | Min Confidence | ✓ |  | 0 | - |
| key_frame | FileField | Key Frame |  |  | - | 最大长度: 100 |
| created_at | DateTimeField | Created At |  |  | - | - |

#### 唯一性约束

- task, segment_index

#### 模型方法

- **adelete()**: 无描述
- **arefresh_from_db()**: 无描述
- **asave()**: 无描述
- **clean_fields()**: Clean all fields and raise a ValidationError containing a dict
of all validation errors if any occur.
- **date_error_message()**: 无描述
- **full_clean()**: Call clean_fields(), clean(), validate_unique(), and
validate_constraints() on the model. Raise a ValidationError for any
errors that occur.
- **get_constraints()**: 无描述
- **get_deferred_fields()**: Return a set containing names of deferred fields for this instance.
- **get_next_by_created_at()**: 无描述
- **get_previous_by_created_at()**: 无描述
- **prepare_database_save()**: 无描述
- **refresh_from_db()**: Reload field values from the database.

By default, the reloading happens from the database this instance was
loaded from, or by the read router if this instance wasn't loaded from
any database. The using parameter will override the default.

Fields can be used to specify which fields to reload. The fields
should be an iterable of field attnames. If fields is None, then
all non-deferred fields are reloaded.

When accessing deferred fields of an instance, the deferred loading
of the field will call this method.
- **save_base()**: Handle the parts of saving which should be done only once per save,
yet need to be done in raw saves, too. This includes some sanity
checks and signal sending.

The 'raw' argument is telling save_base not to save any parent
models and not to do any changes to the values before save. This
is used by fixture loading.
- **serializable_value()**: Return the value of the field name for this instance. If the field is
a foreign key, return the id value instead of the object. If there's
no Field object with this name on the model, return the model
attribute's value.

Used to serialize a field's value (in the serializer, or form output,
for example). Normally, you would just access the attribute directly
and not use this method.
- **unique_error_message()**: 无描述
- **validate_constraints()**: 无描述

---
