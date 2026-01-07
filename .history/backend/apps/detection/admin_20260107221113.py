"""
Admin configuration for detection module.
"""
from django.contrib import admin

from .models import DetectionTask, VideoDetectionSegment


class VideoDetectionSegmentInline(admin.TabularInline):
    """Inline for video detection segments."""
    
    model = VideoDetectionSegment
    extra = 0
    readonly_fields = [
        'segment_index', 'start_time', 'end_time',
        'frame_count', 'smoking_count', 'max_confidence',
        'avg_confidence', 'created_at'
    ]
    can_delete = False


@admin.register(DetectionTask)
class DetectionTaskAdmin(admin.ModelAdmin):
    """DetectionTask admin."""
    
    list_display = [
        'task_id', 'task_name', 'user', 'task_type', 
        'status', 'smoking_detected', 'total_frames',
        'progress', 'created_at'
    ]
    list_filter = ['task_type', 'status', 'smoking_detected', 'created_at']
    search_fields = ['task_id', 'task_name', 'user__username']
    ordering = ['-created_at']
    readonly_fields = [
        'task_id', 'created_at', 'updated_at', 'started_at', 
        'completed_at', 'processing_time'
    ]
    
    fieldsets = (
        ('Basic Info', {'fields': (
            'task_id', 'task_name', 'user', 'task_type', 'status', 'priority'
        )}),
        ('Files', {'fields': (
            'source_file', 'result_file', 'thumbnail'
        )}),
        ('Detection Results', {'fields': (
            'smoking_detected', 'total_frames', 'smoking_frames',
            'max_confidence', 'avg_confidence', 'detection_count'
        )}),
        ('Progress', {'fields': (
            'progress', 'error_message'
        )}),
        ('Settings', {'fields': (
            'confidence_threshold', 'save_result', 'notify_on_complete'
        )}),
        ('Timestamps', {'fields': (
            'created_at', 'updated_at', 'started_at', 
            'completed_at', 'processing_time'
        )}),
    )
    
    inlines = [VideoDetectionSegmentInline]


@admin.register(VideoDetectionSegment)
class VideoDetectionSegmentAdmin(admin.ModelAdmin):
    """VideoDetectionSegment admin."""
    
    list_display = [
        'id', 'task', 'segment_index', 'start_time', 
        'end_time', 'smoking_count', 'max_confidence'
    ]
    list_filter = ['created_at']
    search_fields = ['task__task_id', 'task__task_name']
    ordering = ['task', 'segment_index']
    readonly_fields = ['created_at']
