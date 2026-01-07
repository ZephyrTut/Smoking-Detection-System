"""
Models for camera module.
"""
from django.db import models


class CameraConfig(models.Model):
    """
    Camera configuration model for managing camera devices.
    """
    
    # Area choices
    AREA_CHOICES = [
        ('office', 'Office Area'),
        ('lobby', 'Lobby'),
        ('entrance', 'Entrance'),
        ('stairway', 'Stairway'),
        ('parking', 'Parking Lot'),
        ('outdoor', 'Outdoor'),
        ('other', 'Other'),
    ]
    
    # Basic information
    name = models.CharField(
        max_length=255,
        verbose_name='Camera Name'
    )
    location = models.CharField(
        max_length=255,
        verbose_name='Location'
    )
    area = models.CharField(
        max_length=100,
        choices=AREA_CHOICES,
        default='office',
        verbose_name='Monitoring Area'
    )
    
    # Connection settings
    camera_url = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        verbose_name='Camera URL (RTSP/HTTP)'
    )
    video_file = models.FileField(
        upload_to='camera_videos/',
        blank=True,
        null=True,
        verbose_name='Video File'
    )
    camera_index = models.IntegerField(
        blank=True,
        null=True,
        verbose_name='Camera Index (Local)'
    )
    
    # Status
    is_active = models.BooleanField(
        default=True,
        verbose_name='Is Active'
    )
    is_online = models.BooleanField(
        default=True,
        verbose_name='Is Online'
    )
    
    # Detection settings
    confidence_threshold = models.FloatField(
        default=0.5,
        verbose_name='Confidence Threshold'
    )
    
    # Detection statistics
    total_detection_count = models.IntegerField(
        default=0,
        verbose_name='Total Detection Count'
    )
    last_detection_time = models.DateTimeField(
        blank=True,
        null=True,
        verbose_name='Last Detection Time'
    )
    
    # Description
    description = models.TextField(
        blank=True,
        null=True,
        verbose_name='Description'
    )
    
    # Timestamps
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Created At'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Updated At'
    )
    
    class Meta:
        db_table = 'camera_configs'
        verbose_name = 'Camera Configuration'
        verbose_name_plural = 'Camera Configurations'
        ordering = ['-created_at']
    
    def __str__(self):
        status = "Online" if self.is_online else "Offline"
        return f"{self.name} ({status})"
    
    @property
    def source(self):
        """Get the camera source (URL, file, or index)."""
        if self.camera_url:
            return self.camera_url
        elif self.video_file:
            return self.video_file.path
        elif self.camera_index is not None:
            return self.camera_index
        return None
    
    @property
    def source_type(self):
        """Get the type of camera source."""
        if self.camera_url:
            return 'url'
        elif self.video_file:
            return 'file'
        elif self.camera_index is not None:
            return 'local'
        return None


class CameraDetectionSession(models.Model):
    """
    Camera detection session model for tracking real-time detection sessions.
    """
    
    # Status choices
    STATUS_CHOICES = [
        ('running', 'Running'),
        ('stopped', 'Stopped'),
        ('error', 'Error'),
    ]
    
    # Relationships
    camera = models.ForeignKey(
        CameraConfig,
        on_delete=models.CASCADE,
        related_name='detection_sessions',
        verbose_name='Camera'
    )
    
    # Session information
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='running',
        verbose_name='Status'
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
    avg_confidence = models.FloatField(
        default=0,
        verbose_name='Average Confidence'
    )
    avg_fps = models.FloatField(
        default=0,
        verbose_name='Average FPS'
    )
    
    # Error information
    error_message = models.TextField(
        blank=True,
        null=True,
        verbose_name='Error Message'
    )
    
    # Timestamps
    started_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Started At'
    )
    ended_at = models.DateTimeField(
        blank=True,
        null=True,
        verbose_name='Ended At'
    )
    
    class Meta:
        db_table = 'camera_detection_sessions'
        verbose_name = 'Camera Detection Session'
        verbose_name_plural = 'Camera Detection Sessions'
        ordering = ['-started_at']
    
    def __str__(self):
        return f"{self.camera.name} - Session {self.id}"
    
    @property
    def duration(self):
        """Get session duration in seconds."""
        if self.ended_at:
            return (self.ended_at - self.started_at).total_seconds()
        return None
