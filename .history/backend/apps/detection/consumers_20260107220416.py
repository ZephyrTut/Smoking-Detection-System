"""
WebSocket consumers for detection module.
"""
import json
import logging

from channels.generic.websocket import AsyncWebsocketConsumer

logger = logging.getLogger(__name__)


class DetectionConsumer(AsyncWebsocketConsumer):
    """
    WebSocket consumer for real-time detection updates.
    """
    
    async def connect(self):
        """
        Called when a WebSocket connection is opened.
        """
        self.task_id = self.scope['url_route']['kwargs']['task_id']
        self.room_group_name = f'detection_{self.task_id}'
        
        # Join room group
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        
        await self.accept()
        logger.info(f"WebSocket connected: task_id={self.task_id}")
        
        # Send connection confirmation
        await self.send(text_data=json.dumps({
            'type': 'connection_established',
            'message': f'Connected to detection task {self.task_id}'
        }))
    
    async def disconnect(self, close_code):
        """
        Called when a WebSocket connection is closed.
        """
        # Leave room group
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )
        logger.info(f"WebSocket disconnected: task_id={self.task_id}, code={close_code}")
    
    async def receive(self, text_data):
        """
        Called when a message is received from the WebSocket.
        """
        try:
            data = json.loads(text_data)
            message_type = data.get('type', 'unknown')
            
            if message_type == 'ping':
                await self.send(text_data=json.dumps({
                    'type': 'pong',
                    'message': 'pong'
                }))
        except json.JSONDecodeError:
            logger.error(f"Invalid JSON received: {text_data}")
    
    # ==================== Event Handlers ====================
    
    async def detection_progress(self, event):
        """
        Handle detection progress updates.
        """
        await self.send(text_data=json.dumps({
            'type': 'progress',
            'progress': event['progress'],
            'current_frame': event.get('current_frame', 0),
            'total_frames': event.get('total_frames', 0),
            'message': event.get('message', '')
        }))
    
    async def detection_result(self, event):
        """
        Handle detection result updates (key frames).
        """
        await self.send(text_data=json.dumps({
            'type': 'result',
            'frame_data': event.get('frame_data'),
            'detections': event.get('detections', []),
            'confidence': event.get('confidence', 0),
            'timestamp': event.get('timestamp', 0)
        }))
    
    async def detection_stats(self, event):
        """
        Handle detection statistics updates.
        """
        await self.send(text_data=json.dumps({
            'type': 'stats',
            'detection_count': event.get('detection_count', 0),
            'avg_confidence': event.get('avg_confidence', 0),
            'max_confidence': event.get('max_confidence', 0),
            'processing_time': event.get('processing_time', 0)
        }))
    
    async def detection_completed(self, event):
        """
        Handle detection completion.
        """
        await self.send(text_data=json.dumps({
            'type': 'completed',
            'message': event.get('message', 'Detection completed'),
            'result_url': event.get('result_url'),
            'stats': event.get('stats', {})
        }))
    
    async def detection_error(self, event):
        """
        Handle detection errors.
        """
        await self.send(text_data=json.dumps({
            'type': 'error',
            'message': event.get('message', 'An error occurred'),
            'error_code': event.get('error_code', 'unknown')
        }))
