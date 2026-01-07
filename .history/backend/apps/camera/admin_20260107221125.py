"""
Admin configuration for camera module.
"""
from django.contrib import admin

from .models import CameraConfig, CameraDetectionSession


class CameraDetectionSessionInline(admin.TabularInline):
    """Inline for camera detection sessions."""
    
    model = CameraDetectionSession
    extra = 0
    readonly_fields = [
        'session_id', 'status', 'started_at', 'ended_at',
        'total_frames', 'smoking_frames', 'alert_count'
    ]
    can_delete = False


@admin.register(CameraConfig)
class CameraConfigAdmin(admin.ModelAdmin):
    """CameraConfig admin."""
    
    list_display = [
        'name', 'camera_type', 'source_type', 'area',
        'is_active', 'is_online', 'user', 'created_at'
    ]
    list_filter = ['camera_type', 'source_type', 'area', 'is_active', 'is_online']
    search_fields = ['name', 'description', 'location', 'user__username']
    ordering = ['-created_at']
    readonly_fields = ['created_at', 'updated_at', 'last_online_at']
    
    fieldsets = (
        ('Basic Info', {'fields': (
            'name', 'description', 'user', 'camera_type', 'area'
        )}),
        ('Source Config', {'fields': (
            'source_type', 'url', 'file_path', 'device_index'
        )}),
        ('Connection', {'fields': (
            'username', 'password', 'timeout', 'retry_count', 'retry_interval'
        )}),
        ('Detection Settings', {'fields': (
            'confidence_threshold', 'frame_interval', 'enable_recording',
            'recording_duration', 'enable_alert', 'alert_interval'
        )}),
        ('Status', {'fields': (
            'is_active', 'is_online', 'last_online_at', 'location', 'thumbnail'
        )}),
        ('Timestamps', {'fields': ('created_at', 'updated_at')}),
    )
    
    inlines = [CameraDetectionSessionInline]


@admin.register(CameraDetectionSession)
class CameraDetectionSessionAdmin(admin.ModelAdmin):
    """CameraDetectionSession admin."""
    
    list_display = [
        'session_id', 'camera', 'status', 'started_at',
        'ended_at', 'total_frames', 'smoking_frames', 'alert_count'
    ]
    list_filter = ['status', 'started_at']
    search_fields = ['session_id', 'camera__name']
    ordering = ['-started_at']
    readonly_fields = [
        'session_id', 'started_at', 'ended_at', 'created_at', 'updated_at'
    ]
