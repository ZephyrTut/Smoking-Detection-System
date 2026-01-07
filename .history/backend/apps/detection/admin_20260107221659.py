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
        'frame_count', 'detection_count', 'confidence_max',
        'confidence_avg', 'created_at'
    ]
    can_delete = False


@admin.register(DetectionTask)
class DetectionTaskAdmin(admin.ModelAdmin):
    """DetectionTask admin."""
    
    list_display = [
        'id', 'task_name', 'user', 'detection_type', 
        'status', 'detection_count', 'total_frames',
        'progress', 'created_at'
    ]
    list_filter = ['detection_type', 'status', 'created_at']
    search_fields = ['id', 'task_name', 'user__username']
    ordering = ['-created_at']
    readonly_fields = [
        'id', 'created_at', 'started_at', 
        'completed_at', 'processing_time'
    ]
    
    fieldsets = (
        ('Basic Info', {'fields': (
            'task_name', 'user', 'detection_type', 'status'
        )}),
        ('Files', {'fields': (
            'input_file', 'input_file_name', 'input_file_size',
            'output_file', 'output_file_name'
        )}),
        ('Detection Results', {'fields': (
            'detection_count', 'total_frames', 'processed_frames'
        )}),
        ('Settings', {'fields': (
            'confidence_threshold', 'error_message'
        )}),
        ('Timestamps', {'fields': (
            'created_at', 'started_at', 
            'completed_at', 'processing_time'
        )}),
        ('Extra', {'fields': ('extra_data',)}),
    )
    
    inlines = [VideoDetectionSegmentInline]


@admin.register(VideoDetectionSegment)
class VideoDetectionSegmentAdmin(admin.ModelAdmin):
    """VideoDetectionSegment admin."""
    
    list_display = [
        'id', 'task', 'segment_index', 'start_time', 
        'end_time', 'detection_count', 'confidence_max'
    ]
    list_filter = ['created_at']
    search_fields = ['task__task_name']
    ordering = ['task', 'segment_index']
    readonly_fields = ['created_at']
