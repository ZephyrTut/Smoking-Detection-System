"""
Detection Service for managing detection tasks.

This module provides high-level services for:
- Image detection with result storage
- Video detection with progress tracking
- Result file management
"""
import os
import time
import json
import base64
import logging
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Optional, Callable

import cv2
import numpy as np
from django.conf import settings
from django.utils import timezone

from .detector import YOLODetector, get_detector, DetectionResult, VideoInfo
from .file_service import FileUploadService

logger = logging.getLogger(__name__)


class DetectionService:
    """
    High-level detection service for processing detection tasks.
    """
    
    def __init__(self, detector: Optional[YOLODetector] = None):
        """
        Initialize detection service.
        
        Args:
            detector: Optional YOLODetector instance, uses global instance if not provided
        """
        self.detector = detector or get_detector()
    
    def process_image(
        self,
        task,
        progress_callback: Optional[Callable] = None
    ) -> Dict[str, Any]:
        """
        Process an image detection task.
        
        Args:
            task: DetectionTask model instance
            progress_callback: Optional callback for progress updates
            
        Returns:
            Dictionary with detection results and statistics
        """
        from apps.detection.models import DetectionTask
        
        # Update task status
        task.status = 'processing'
        task.started_at = timezone.now()
        task.save()
        
        if progress_callback:
            progress_callback(0, 'Starting detection...')
        
        try:
            # Get input file path
            input_path = os.path.join(
                settings.MEDIA_ROOT,
                str(task.input_file)
            )
            
            if not os.path.exists(input_path):
                raise FileNotFoundError(f"Input file not found: {input_path}")
            
            start_time = time.time()
            
            # Run detection
            result, annotated_img = self.detector.detect_image(
                input_path,
                confidence_threshold=task.confidence_threshold,
                draw_boxes=True
            )
            
            if progress_callback:
                progress_callback(50, 'Detection complete, saving results...')
            
            # Save result image
            output_path = None
            if annotated_img is not None:
                output_filename = f"result_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
                output_rel_path = FileUploadService.get_result_path(output_filename)
                output_path = os.path.join(settings.MEDIA_ROOT, output_rel_path)
                
                # Ensure directory exists
                os.makedirs(os.path.dirname(output_path), exist_ok=True)
                
                # Save image
                cv2.imwrite(output_path, annotated_img)
                
                task.output_file = output_rel_path
                task.output_file_name = output_filename
            
            processing_time = time.time() - start_time
            
            # Update task with results
            task.status = 'completed'
            task.detection_count = result.detection_count
            task.total_frames = 1
            task.processed_frames = 1
            task.processing_time = processing_time
            task.completed_at = timezone.now()
            task.extra_data = result.to_dict()
            task.save()
            
            if progress_callback:
                progress_callback(100, 'Complete')
            
            return {
                'success': True,
                'task_id': task.id,
                'detection_count': result.detection_count,
                'max_confidence': result.max_confidence,
                'avg_confidence': result.avg_confidence,
                'processing_time': processing_time,
                'output_file': str(task.output_file) if task.output_file else None,
                'detections': result.to_dict()
            }
            
        except Exception as e:
            logger.error(f"Image detection failed for task {task.id}: {e}")
            task.status = 'failed'
            task.error_message = str(e)
            task.completed_at = timezone.now()
            task.save()
            
            return {
                'success': False,
                'task_id': task.id,
                'error': str(e)
            }
    
    def process_video(
        self,
        task,
        progress_callback: Optional[Callable] = None,
        frame_callback: Optional[Callable] = None,
        segment_duration: float = 10.0
    ) -> Dict[str, Any]:
        """
        Process a video detection task.
        
        Args:
            task: DetectionTask model instance
            progress_callback: Callback(progress_percent, message)
            frame_callback: Callback(frame_idx, result, annotated_frame)
            segment_duration: Duration of each segment in seconds
            
        Returns:
            Dictionary with detection results and statistics
        """
        from apps.detection.models import DetectionTask, VideoDetectionSegment
        
        # Update task status
        task.status = 'processing'
        task.started_at = timezone.now()
        task.save()
        
        if progress_callback:
            progress_callback(0, 'Initializing video processing...')
        
        try:
            # Get input file path
            input_path = os.path.join(
                settings.MEDIA_ROOT,
                str(task.input_file)
            )
            
            if not os.path.exists(input_path):
                raise FileNotFoundError(f"Input file not found: {input_path}")
            
            # Get video info
            video_info = self.detector.get_video_info(input_path)
            task.total_frames = video_info.total_frames
            task.save()
            
            if progress_callback:
                progress_callback(5, f'Video loaded: {video_info.total_frames} frames')
            
            start_time = time.time()
            
            # Prepare output video
            output_filename = f"result_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp4"
            output_rel_path = FileUploadService.get_result_path(output_filename)
            output_path = os.path.join(settings.MEDIA_ROOT, output_rel_path)
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            
            # Statistics
            total_detections = 0
            all_confidences = []
            
            # Segment tracking
            segment_frames = int(segment_duration * video_info.fps) if video_info.fps > 0 else 300
            current_segment_idx = 0
            segment_data = {
                'detection_count': 0,
                'frame_count': 0,
                'confidences': [],
                'start_frame': 0
            }
            
            def create_segment(seg_idx: int, seg_data: dict, fps: float):
                """Create a segment record."""
                start_time = seg_data['start_frame'] / fps if fps > 0 else 0
                end_time = (seg_data['start_frame'] + seg_data['frame_count']) / fps if fps > 0 else 0
                
                avg_conf = np.mean(seg_data['confidences']) if seg_data['confidences'] else 0
                max_conf = max(seg_data['confidences']) if seg_data['confidences'] else 0
                min_conf = min(seg_data['confidences']) if seg_data['confidences'] else 0
                
                VideoDetectionSegment.objects.create(
                    task=task,
                    segment_index=seg_idx,
                    start_time=start_time,
                    end_time=end_time,
                    detection_count=seg_data['detection_count'],
                    frame_count=seg_data['frame_count'],
                    confidence_avg=avg_conf,
                    confidence_max=max_conf,
                    confidence_min=min_conf
                )
            
            # Process video
            def video_progress_callback(current, total):
                progress = int(5 + (current / total) * 90)
                if progress_callback:
                    progress_callback(progress, f'Processing frame {current}/{total}')
            
            stats = self.detector.create_result_video(
                input_path,
                output_path,
                confidence_threshold=task.confidence_threshold,
                progress_callback=video_progress_callback
            )
            
            # For now, create a single segment with overall stats
            # In a more advanced implementation, we would track per-segment stats
            VideoDetectionSegment.objects.create(
                task=task,
                segment_index=0,
                start_time=0,
                end_time=video_info.duration,
                detection_count=stats['total_detections'],
                frame_count=stats['processed_frames'],
                confidence_avg=stats.get('avg_confidence', 0),
                confidence_max=stats.get('max_confidence', 0),
                confidence_min=0
            )
            
            processing_time = time.time() - start_time
            
            # Update task
            task.status = 'completed'
            task.output_file = output_rel_path
            task.output_file_name = output_filename
            task.detection_count = stats['total_detections']
            task.processed_frames = stats['processed_frames']
            task.processing_time = processing_time
            task.completed_at = timezone.now()
            task.extra_data = {
                'video_info': video_info.to_dict(),
                'detection_frames': stats['detection_frames'],
                'max_confidence': stats['max_confidence'],
                'avg_confidence': stats['avg_confidence']
            }
            task.save()
            
            if progress_callback:
                progress_callback(100, 'Complete')
            
            return {
                'success': True,
                'task_id': task.id,
                'video_info': video_info.to_dict(),
                'detection_count': stats['total_detections'],
                'detection_frames': stats['detection_frames'],
                'processed_frames': stats['processed_frames'],
                'max_confidence': stats['max_confidence'],
                'avg_confidence': stats['avg_confidence'],
                'processing_time': processing_time,
                'output_file': output_rel_path
            }
            
        except Exception as e:
            logger.error(f"Video detection failed for task {task.id}: {e}")
            task.status = 'failed'
            task.error_message = str(e)
            task.completed_at = timezone.now()
            task.save()
            
            return {
                'success': False,
                'task_id': task.id,
                'error': str(e)
            }
    
    def get_video_info(self, video_path: str) -> Dict[str, Any]:
        """Get video information."""
        full_path = os.path.join(settings.MEDIA_ROOT, video_path)
        info = self.detector.get_video_info(full_path)
        return info.to_dict()
    
    @staticmethod
    def encode_frame_base64(frame: np.ndarray, quality: int = 85) -> str:
        """
        Encode a frame as base64 JPEG string.
        
        Args:
            frame: OpenCV image (BGR format)
            quality: JPEG quality (0-100)
            
        Returns:
            Base64 encoded string
        """
        encode_params = [cv2.IMWRITE_JPEG_QUALITY, quality]
        _, buffer = cv2.imencode('.jpg', frame, encode_params)
        return base64.b64encode(buffer).decode('utf-8')
    
    @staticmethod
    def decode_base64_frame(base64_str: str) -> np.ndarray:
        """
        Decode a base64 string to OpenCV image.
        
        Args:
            base64_str: Base64 encoded image string
            
        Returns:
            OpenCV image (BGR format)
        """
        img_data = base64.b64decode(base64_str)
        nparr = np.frombuffer(img_data, np.uint8)
        return cv2.imdecode(nparr, cv2.IMREAD_COLOR)


# Global service instance
_detection_service = None


def get_detection_service() -> DetectionService:
    """Get the global DetectionService instance."""
    global _detection_service
    if _detection_service is None:
        _detection_service = DetectionService()
    return _detection_service
