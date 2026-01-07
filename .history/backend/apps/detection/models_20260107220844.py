"""
Models for detection module.
"""
from django.conf import settings
from django.db import models


class DetectionTask(models.Model):
    """
    Detection task model for storing image/video detection tasks.
    """
    
    # Detection type choices
    DETECTION_TYPE_CHOICES = [
        ('image', 'Image'),
        ('video', 'Video'),
        ('camera', 'Camera'),
    ]
    
    # Status choices
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('cancelled', 'Cancelled'),
    ]
    
    # Relationships
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='detection_tasks',
        verbose_name='User'
    )
    
    # Task information
    task_name = models.CharField(
        max_length=255,
        verbose_name='Task Name'
    )
    detection_type = models.CharField(
        max_length=20,
        choices=DETECTION_TYPE_CHOICES,
        verbose_name='Detection Type'
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending',
        db_index=True,
        verbose_name='Status'
    )
    
    # Input file information
    input_file = models.FileField(
        upload_to='uploads/%Y/%m/%d/',
        blank=True,
        null=True,
        verbose_name='Input File'
    )
    input_file_name = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        verbose_name='Input File Name'
    )
    input_file_size = models.BigIntegerField(
        blank=True,
        null=True,
        verbose_name='Input File Size (bytes)'
    )
    
    # Output file information
    output_file = models.FileField(
        upload_to='results/%Y/%m/%d/',
        blank=True,
        null=True,
        verbose_name='Output File'
    )
    output_file_name = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        verbose_name='Output File Name'
    )
    
    # Detection parameters
    confidence_threshold = models.FloatField(
        default=0.5,
        verbose_name='Confidence Threshold'
    )
    
    # Detection results
    detection_count = models.IntegerField(
        default=0,
        verbose_name='Detection Count'
    )
    total_frames = models.IntegerField(
        default=0,
        verbose_name='Total Frames'
    )
    processed_frames = models.IntegerField(
        default=0,
        verbose_name='Processed Frames'
    )
    
    # Processing information
    processing_time = models.FloatField(
        blank=True,
        null=True,
        verbose_name='Processing Time (seconds)'
    )
    error_message = models.TextField(
        blank=True,
        null=True,
        verbose_name='Error Message'
    )
    
    # Extra data (JSON)
    extra_data = models.JSONField(
        blank=True,
        null=True,
        verbose_name='Extra Data'
    )
    
    # Timestamps
    created_at = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
        verbose_name='Created At'
    )
    started_at = models.DateTimeField(
        blank=True,
        null=True,
        verbose_name='Started At'
    )
    completed_at = models.DateTimeField(
        blank=True,
        null=True,
        verbose_name='Completed At'
    )
    
    class Meta:
        db_table = 'detection_tasks'
        verbose_name = 'Detection Task'
        verbose_name_plural = 'Detection Tasks'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', 'status']),
            models.Index(fields=['detection_type', 'status']),
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self):
        return f"{self.task_name} ({self.get_status_display()})"
    
    @property
    def progress(self):
        """Calculate detection progress percentage."""
        if self.total_frames == 0:
            return 0
        return round((self.processed_frames / self.total_frames) * 100, 2)
    
    @property
    def is_completed(self):
        """Check if task is completed."""
        return self.status == 'completed'
    
    @property
    def is_failed(self):
        """Check if task has failed."""
        return self.status == 'failed'


class VideoDetectionSegment(models.Model):
    """
    Video detection segment model for storing segment-wise detection statistics.
    """
    
    # Relationships
    task = models.ForeignKey(
        DetectionTask,
        on_delete=models.CASCADE,
        related_name='segments',
        verbose_name='Detection Task'
    )
    
    # Segment information
    segment_index = models.IntegerField(
        verbose_name='Segment Index'
    )
    start_time = models.FloatField(
        verbose_name='Start Time (seconds)'
    )
    end_time = models.FloatField(
        verbose_name='End Time (seconds)'
    )
    
    # Detection statistics
    detection_count = models.IntegerField(
        default=0,
        verbose_name='Detection Count'
    )
    frame_count = models.IntegerField(
        default=0,
        verbose_name='Frame Count'
    )
    confidence_avg = models.FloatField(
        default=0,
        verbose_name='Average Confidence'
    )
    confidence_max = models.FloatField(
        default=0,
        verbose_name='Max Confidence'
    )
    confidence_min = models.FloatField(
        default=0,
        verbose_name='Min Confidence'
    )
    
    # Key frame data
    key_frame = models.ImageField(
        upload_to='keyframes/%Y/%m/%d/',
        blank=True,
        null=True,
        verbose_name='Key Frame'
    )
    
    # Timestamps
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Created At'
    )
    
    class Meta:
        db_table = 'video_detection_segments'
        verbose_name = 'Video Detection Segment'
        verbose_name_plural = 'Video Detection Segments'
        ordering = ['task', 'segment_index']
        unique_together = ['task', 'segment_index']
    
    def __str__(self):
        return f"Task {self.task_id} - Segment {self.segment_index}"
    
    @property
    def duration(self):
        """Get segment duration in seconds."""
        return self.end_time - self.start_time
