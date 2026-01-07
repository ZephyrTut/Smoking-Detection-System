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
        'status', 'started_at', 'ended_at',
        'frame_count', 'detection_count', 'avg_confidence'
    ]
    can_delete = False


@admin.register(CameraConfig)
class CameraConfigAdmin(admin.ModelAdmin):
    """CameraConfig admin."""
    
    list_display = [
        'name', 'location', 'area',
        'is_active', 'is_online', 'total_detection_count', 'created_at'
    ]
    list_filter = ['area', 'is_active', 'is_online']
    search_fields = ['name', 'description', 'location']
    ordering = ['-created_at']
    readonly_fields = ['created_at', 'updated_at', 'last_detection_time']
    
    fieldsets = (
        ('Basic Info', {'fields': (
            'name', 'location', 'area', 'description'
        )}),
        ('Source Config', {'fields': (
            'camera_url', 'video_file', 'camera_index'
        )}),
        ('Detection Settings', {'fields': (
            'confidence_threshold',
        )}),
        ('Status', {'fields': (
            'is_active', 'is_online', 'total_detection_count', 'last_detection_time'
        )}),
        ('Timestamps', {'fields': ('created_at', 'updated_at')}),
    )
    
    inlines = [CameraDetectionSessionInline]


@admin.register(CameraDetectionSession)
class CameraDetectionSessionAdmin(admin.ModelAdmin):
    """CameraDetectionSession admin."""
    
    list_display = [
        'id', 'camera', 'status', 'started_at',
        'ended_at', 'frame_count', 'detection_count', 'avg_confidence'
    ]
    list_filter = ['status', 'started_at']
    search_fields = ['camera__name']
    ordering = ['-started_at']
    readonly_fields = [
        'started_at', 'ended_at'
    ]
