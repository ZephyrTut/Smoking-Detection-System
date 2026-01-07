"""
YOLOv8 Detection Service for smoking detection.

This module provides a unified interface for performing object detection
using YOLOv8 models on images, videos, and camera streams.
"""
import os
import time
import logging
from pathlib import Path
from typing import List, Dict, Any, Optional, Generator, Tuple, Union
from dataclasses import dataclass, field
from threading import Lock

import cv2
import numpy as np
from django.conf import settings

logger = logging.getLogger(__name__)


@dataclass
class DetectionResult:
    """Data class for storing detection results."""
    
    boxes: List[List[float]] = field(default_factory=list)  # [[x1, y1, x2, y2], ...]
    scores: List[float] = field(default_factory=list)       # confidence scores
    classes: List[int] = field(default_factory=list)        # class indices
    class_names: List[str] = field(default_factory=list)    # class names
    
    # Statistics
    detection_count: int = 0
    max_confidence: float = 0.0
    avg_confidence: float = 0.0
    
    # Metadata
    image_width: int = 0
    image_height: int = 0
    inference_time: float = 0.0
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert result to dictionary."""
        return {
            'boxes': self.boxes,
            'scores': self.scores,
            'classes': self.classes,
            'class_names': self.class_names,
            'detection_count': self.detection_count,
            'max_confidence': self.max_confidence,
            'avg_confidence': self.avg_confidence,
            'image_size': {
                'width': self.image_width,
                'height': self.image_height
            },
            'inference_time': self.inference_time
        }


@dataclass
class VideoInfo:
    """Data class for video information."""
    
    width: int = 0
    height: int = 0
    fps: float = 0.0
    total_frames: int = 0
    duration: float = 0.0
    codec: str = ''
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            'width': self.width,
            'height': self.height,
            'fps': self.fps,
            'total_frames': self.total_frames,
            'duration': self.duration,
            'codec': self.codec
        }


class YOLODetector:
    """
    YOLOv8 Detector class for smoking detection.
    
    This class provides methods for:
    - Loading YOLOv8 models
    - Detecting objects in images
    - Processing videos frame by frame
    - Real-time camera stream detection
    
    Attributes:
        model: The loaded YOLO model
        model_path: Path to the model file
        confidence_threshold: Minimum confidence for detections
        device: Device to run inference on (cpu/cuda)
    """
    
    _instance = None
    _lock = Lock()
    
    def __new__(cls, *args, **kwargs):
        """Singleton pattern to avoid loading model multiple times."""
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(
        self,
        model_path: Optional[str] = None,
        confidence_threshold: float = 0.5,
        device: Optional[str] = None
    ):
        """
        Initialize the YOLOv8 detector.
        
        Args:
            model_path: Path to the YOLO model file (.pt)
            confidence_threshold: Minimum confidence threshold (0-1)
            device: Device to use ('cpu', 'cuda', 'cuda:0', etc.)
        """
        # Only initialize once
        if hasattr(self, '_initialized') and self._initialized:
            return
        
        self.model = None
        self.model_path = model_path or getattr(
            settings, 'YOLO_MODEL_PATH', 'models/best.pt'
        )
        self.confidence_threshold = confidence_threshold
        self.device = device or ('cuda' if self._check_cuda() else 'cpu')
        self.class_names = ['smoking']  # Default class names
        
        self._initialized = True
        logger.info(f"YOLODetector initialized with device: {self.device}")
    
    def _check_cuda(self) -> bool:
        """Check if CUDA is available."""
        try:
            import torch
            return torch.cuda.is_available()
        except ImportError:
            return False
    
    def load_model(self, model_path: Optional[str] = None) -> bool:
        """
        Load the YOLO model.
        
        Args:
            model_path: Optional path to model file, uses default if not provided
            
        Returns:
            bool: True if model loaded successfully
        """
        try:
            from ultralytics import YOLO
            
            path = model_path or self.model_path
            
            # Handle relative paths
            if not os.path.isabs(path):
                path = os.path.join(settings.BASE_DIR, path)
            
            # Check if model file exists
            if not os.path.exists(path):
                logger.warning(f"Model file not found: {path}, using pretrained yolov8n")
                # Use pretrained model as fallback
                self.model = YOLO('yolov8n.pt')
            else:
                self.model = YOLO(path)
            
            # Move to device
            self.model.to(self.device)
            
            # Get class names from model
            if hasattr(self.model, 'names'):
                self.class_names = list(self.model.names.values())
            
            logger.info(f"Model loaded successfully from {path}")
            logger.info(f"Classes: {self.class_names}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            return False
    
    def ensure_model_loaded(self):
        """Ensure model is loaded before inference."""
        if self.model is None:
            self.load_model()
    
    def detect_image(
        self,
        image: Union[str, np.ndarray],
        confidence_threshold: Optional[float] = None,
        draw_boxes: bool = False
    ) -> Tuple[DetectionResult, Optional[np.ndarray]]:
        """
        Detect objects in an image.
        
        Args:
            image: Image path or numpy array (BGR format)
            confidence_threshold: Override default confidence threshold
            draw_boxes: Whether to draw detection boxes on image
            
        Returns:
            Tuple of (DetectionResult, annotated_image or None)
        """
        self.ensure_model_loaded()
        
        conf = confidence_threshold or self.confidence_threshold
        
        # Load image if path is provided
        if isinstance(image, str):
            img = cv2.imread(image)
            if img is None:
                raise ValueError(f"Could not load image: {image}")
        else:
            img = image.copy()
        
        height, width = img.shape[:2]
        
        # Run inference
        start_time = time.time()
        results = self.model(img, conf=conf, verbose=False)
        inference_time = time.time() - start_time
        
        # Parse results
        result = self._parse_results(results[0], width, height, inference_time)
        
        # Draw boxes if requested
        annotated_img = None
        if draw_boxes and result.detection_count > 0:
            annotated_img = self._draw_boxes(img, result)
        elif draw_boxes:
            annotated_img = img
        
        return result, annotated_img
    
    def detect_video(
        self,
        video_path: str,
        confidence_threshold: Optional[float] = None,
        frame_skip: int = 0,
        draw_boxes: bool = True,
        callback: Optional[callable] = None
    ) -> Generator[Tuple[int, DetectionResult, Optional[np.ndarray]], None, None]:
        """
        Process video frame by frame with detection.
        
        Args:
            video_path: Path to video file
            confidence_threshold: Override default confidence threshold
            frame_skip: Number of frames to skip between detections
            draw_boxes: Whether to draw detection boxes
            callback: Optional callback function(frame_idx, total_frames, result)
            
        Yields:
            Tuple of (frame_index, DetectionResult, annotated_frame or None)
        """
        self.ensure_model_loaded()
        
        conf = confidence_threshold or self.confidence_threshold
        
        cap = cv2.VideoCapture(video_path)
        if not cap.isOpened():
            raise ValueError(f"Could not open video: {video_path}")
        
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        fps = cap.get(cv2.CAP_PROP_FPS)
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        
        frame_idx = 0
        
        try:
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                
                # Skip frames if specified
                if frame_skip > 0 and frame_idx % (frame_skip + 1) != 0:
                    frame_idx += 1
                    continue
                
                # Run detection
                result, annotated = self.detect_image(
                    frame, 
                    confidence_threshold=conf,
                    draw_boxes=draw_boxes
                )
                
                # Call callback if provided
                if callback:
                    callback(frame_idx, total_frames, result)
                
                yield frame_idx, result, annotated
                frame_idx += 1
                
        finally:
            cap.release()
    
    def get_video_info(self, video_path: str) -> VideoInfo:
        """
        Get video information.
        
        Args:
            video_path: Path to video file
            
        Returns:
            VideoInfo object with video metadata
        """
        cap = cv2.VideoCapture(video_path)
        if not cap.isOpened():
            raise ValueError(f"Could not open video: {video_path}")
        
        try:
            info = VideoInfo(
                width=int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)),
                height=int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)),
                fps=cap.get(cv2.CAP_PROP_FPS),
                total_frames=int(cap.get(cv2.CAP_PROP_FRAME_COUNT)),
                codec=self._get_codec(cap)
            )
            
            if info.fps > 0:
                info.duration = info.total_frames / info.fps
            
            return info
            
        finally:
            cap.release()
    
    def _get_codec(self, cap: cv2.VideoCapture) -> str:
        """Get video codec string."""
        fourcc = int(cap.get(cv2.CAP_PROP_FOURCC))
        return ''.join([chr((fourcc >> 8 * i) & 0xFF) for i in range(4)])
    
    def _parse_results(
        self,
        result,
        img_width: int,
        img_height: int,
        inference_time: float
    ) -> DetectionResult:
        """Parse YOLO detection results."""
        detection = DetectionResult(
            image_width=img_width,
            image_height=img_height,
            inference_time=inference_time
        )
        
        if result.boxes is None or len(result.boxes) == 0:
            return detection
        
        boxes = result.boxes.xyxy.cpu().numpy()
        scores = result.boxes.conf.cpu().numpy()
        classes = result.boxes.cls.cpu().numpy().astype(int)
        
        detection.boxes = boxes.tolist()
        detection.scores = scores.tolist()
        detection.classes = classes.tolist()
        detection.class_names = [
            self.class_names[c] if c < len(self.class_names) else f'class_{c}'
            for c in classes
        ]
        
        detection.detection_count = len(boxes)
        if len(scores) > 0:
            detection.max_confidence = float(np.max(scores))
            detection.avg_confidence = float(np.mean(scores))
        
        return detection
    
    def _draw_boxes(
        self,
        image: np.ndarray,
        result: DetectionResult,
        color: Tuple[int, int, int] = (0, 0, 255),
        thickness: int = 2
    ) -> np.ndarray:
        """Draw detection boxes on image."""
        img = image.copy()
        
        for i, box in enumerate(result.boxes):
            x1, y1, x2, y2 = map(int, box)
            score = result.scores[i]
            class_name = result.class_names[i]
            
            # Draw box
            cv2.rectangle(img, (x1, y1), (x2, y2), color, thickness)
            
            # Draw label
            label = f'{class_name}: {score:.2f}'
            font_scale = 0.6
            font_thickness = 1
            (text_width, text_height), baseline = cv2.getTextSize(
                label, cv2.FONT_HERSHEY_SIMPLEX, font_scale, font_thickness
            )
            
            # Label background
            cv2.rectangle(
                img,
                (x1, y1 - text_height - baseline - 5),
                (x1 + text_width, y1),
                color,
                -1
            )
            
            # Label text
            cv2.putText(
                img,
                label,
                (x1, y1 - baseline - 2),
                cv2.FONT_HERSHEY_SIMPLEX,
                font_scale,
                (255, 255, 255),
                font_thickness
            )
        
        return img
    
    def process_camera_stream(
        self,
        camera_source: Union[str, int],
        confidence_threshold: Optional[float] = None,
        frame_callback: Optional[callable] = None,
        stop_event: Optional[Any] = None
    ) -> Generator[Tuple[int, DetectionResult, np.ndarray], None, None]:
        """
        Process real-time camera stream.
        
        Args:
            camera_source: Camera URL (RTSP/HTTP) or device index
            confidence_threshold: Override default confidence threshold
            frame_callback: Optional callback for each frame
            stop_event: Threading event to stop processing
            
        Yields:
            Tuple of (frame_index, DetectionResult, annotated_frame)
        """
        self.ensure_model_loaded()
        
        conf = confidence_threshold or self.confidence_threshold
        
        cap = cv2.VideoCapture(camera_source)
        if not cap.isOpened():
            raise ValueError(f"Could not open camera: {camera_source}")
        
        frame_idx = 0
        
        try:
            while True:
                # Check stop event
                if stop_event and stop_event.is_set():
                    break
                
                ret, frame = cap.read()
                if not ret:
                    logger.warning("Failed to read frame, retrying...")
                    time.sleep(0.1)
                    continue
                
                # Run detection
                result, annotated = self.detect_image(
                    frame,
                    confidence_threshold=conf,
                    draw_boxes=True
                )
                
                # Call callback if provided
                if frame_callback:
                    frame_callback(frame_idx, result, annotated)
                
                yield frame_idx, result, annotated
                frame_idx += 1
                
        finally:
            cap.release()
    
    def create_result_video(
        self,
        video_path: str,
        output_path: str,
        confidence_threshold: Optional[float] = None,
        frame_skip: int = 0,
        progress_callback: Optional[callable] = None
    ) -> Dict[str, Any]:
        """
        Create a result video with detection annotations.
        
        Args:
            video_path: Input video path
            output_path: Output video path
            confidence_threshold: Confidence threshold
            frame_skip: Frames to skip between detections
            progress_callback: Callback(current, total) for progress
            
        Returns:
            Dictionary with processing statistics
        """
        self.ensure_model_loaded()
        
        # Get video info
        video_info = self.get_video_info(video_path)
        
        # Create video writer
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(
            output_path,
            fourcc,
            video_info.fps,
            (video_info.width, video_info.height)
        )
        
        # Statistics
        stats = {
            'total_frames': video_info.total_frames,
            'processed_frames': 0,
            'detection_frames': 0,
            'total_detections': 0,
            'max_confidence': 0.0,
            'confidences': [],
            'processing_time': 0.0
        }
        
        start_time = time.time()
        cap = cv2.VideoCapture(video_path)
        frame_idx = 0
        
        try:
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                
                # Skip frames if specified
                if frame_skip > 0 and frame_idx % (frame_skip + 1) != 0:
                    out.write(frame)
                    frame_idx += 1
                    continue
                
                # Run detection
                result, annotated = self.detect_image(
                    frame,
                    confidence_threshold=confidence_threshold,
                    draw_boxes=True
                )
                
                # Write frame
                out.write(annotated if annotated is not None else frame)
                
                # Update statistics
                stats['processed_frames'] += 1
                if result.detection_count > 0:
                    stats['detection_frames'] += 1
                    stats['total_detections'] += result.detection_count
                    stats['confidences'].extend(result.scores)
                    stats['max_confidence'] = max(
                        stats['max_confidence'],
                        result.max_confidence
                    )
                
                # Progress callback
                if progress_callback:
                    progress_callback(frame_idx + 1, video_info.total_frames)
                
                frame_idx += 1
                
        finally:
            cap.release()
            out.release()
        
        stats['processing_time'] = time.time() - start_time
        
        # Calculate average confidence
        if stats['confidences']:
            stats['avg_confidence'] = float(np.mean(stats['confidences']))
        else:
            stats['avg_confidence'] = 0.0
        
        del stats['confidences']  # Remove raw list
        
        return stats


# Global detector instance
_detector = None


def get_detector() -> YOLODetector:
    """Get the global YOLODetector instance."""
    global _detector
    if _detector is None:
        _detector = YOLODetector()
    return _detector
