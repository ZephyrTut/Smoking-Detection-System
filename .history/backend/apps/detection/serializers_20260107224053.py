"""
Serializers for detection module.
"""
import os
from rest_framework import serializers
from django.conf import settings

from .models import DetectionTask, VideoDetectionSegment


class DetectionTaskSerializer(serializers.ModelSerializer):
    """Serializer for DetectionTask model."""
    
    progress = serializers.ReadOnlyField()
    
    class Meta:
        model = DetectionTask
        fields = [
            'id', 'task_name', 'detection_type', 'status',
            'input_file', 'input_file_name', 'input_file_size',
            'output_file', 'output_file_name',
            'confidence_threshold', 'detection_count',
            'total_frames', 'processed_frames', 'progress',
            'processing_time', 'error_message',
            'created_at', 'started_at', 'completed_at'
        ]
        read_only_fields = [
            'id', 'status', 'output_file', 'output_file_name',
            'detection_count', 'total_frames', 'processed_frames',
            'progress', 'processing_time', 'error_message',
            'created_at', 'started_at', 'completed_at'
        ]


class DetectionTaskListSerializer(serializers.ModelSerializer):
    """Simplified serializer for task list."""
    
    progress = serializers.ReadOnlyField()
    
    class Meta:
        model = DetectionTask
        fields = [
            'id', 'task_name', 'detection_type', 'status',
            'input_file_name', 'detection_count', 'progress',
            'created_at', 'completed_at'
        ]


class VideoDetectionSegmentSerializer(serializers.ModelSerializer):
    """Serializer for VideoDetectionSegment model."""
    
    duration = serializers.ReadOnlyField()
    
    class Meta:
        model = VideoDetectionSegment
        fields = [
            'id', 'segment_index', 'start_time', 'end_time', 'duration',
            'detection_count', 'frame_count',
            'confidence_avg', 'confidence_max', 'confidence_min',
            'key_frame', 'created_at'
        ]


class FileUploadSerializer(serializers.Serializer):
    """Serializer for file upload."""
    
    file = serializers.FileField(required=True)
    task_name = serializers.CharField(max_length=255, required=False)
    confidence_threshold = serializers.FloatField(
        min_value=0.1, max_value=1.0, default=0.5, required=False
    )
    
    # Allowed file extensions
    IMAGE_EXTENSIONS = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp']
    VIDEO_EXTENSIONS = ['.mp4', '.avi', '.mov', '.mkv', '.wmv', '.flv', '.webm']
    
    def validate_file(self, value):
        """Validate uploaded file."""
        # Check file size (max 100MB from settings)
        max_size = getattr(settings, 'MAX_UPLOAD_SIZE', 100 * 1024 * 1024)
        if value.size > max_size:
            raise serializers.ValidationError(
                f'File too large. Max size: {max_size / (1024*1024):.0f}MB'
            )
        
        # Get file extension
        ext = os.path.splitext(value.name)[1].lower()
        
        # Check if extension is allowed
        all_extensions = self.IMAGE_EXTENSIONS + self.VIDEO_EXTENSIONS
        if ext not in all_extensions:
            raise serializers.ValidationError(
                f'Unsupported file type. Allowed: {", ".join(all_extensions)}'
            )
        
        return value
    
    def get_detection_type(self, file):
        """Determine detection type based on file extension."""
        ext = os.path.splitext(file.name)[1].lower()
        if ext in self.IMAGE_EXTENSIONS:
            return 'image'
        elif ext in self.VIDEO_EXTENSIONS:
            return 'video'
        return None


class ImageUploadSerializer(FileUploadSerializer):
    """Serializer specifically for image upload."""
    
    def validate_file(self, value):
        """Validate image file."""
        value = super().validate_file(value)
        
        ext = os.path.splitext(value.name)[1].lower()
        if ext not in self.IMAGE_EXTENSIONS:
            raise serializers.ValidationError(
                f'Only image files allowed. Supported: {", ".join(self.IMAGE_EXTENSIONS)}'
            )
        
        return value


class VideoUploadSerializer(FileUploadSerializer):
    """Serializer specifically for video upload."""
    
    def validate_file(self, value):
        """Validate video file."""
        value = super().validate_file(value)
        
        ext = os.path.splitext(value.name)[1].lower()
        if ext not in self.VIDEO_EXTENSIONS:
            raise serializers.ValidationError(
                f'Only video files allowed. Supported: {", ".join(self.VIDEO_EXTENSIONS)}'
            )
        
        return value


class TaskResultSerializer(serializers.ModelSerializer):
    """Serializer for task detection result."""
    
    progress = serializers.ReadOnlyField()
    segments = VideoDetectionSegmentSerializer(many=True, read_only=True)
    
    class Meta:
        model = DetectionTask
        fields = [
            'id', 'task_name', 'detection_type', 'status',
            'input_file', 'input_file_name', 'input_file_size',
            'output_file', 'output_file_name',
            'confidence_threshold', 'detection_count',
            'total_frames', 'processed_frames', 'progress',
            'processing_time', 'error_message', 'extra_data',
            'created_at', 'started_at', 'completed_at',
            'segments'
        ]
