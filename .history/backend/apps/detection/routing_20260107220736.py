"""
WebSocket URL routing for detection module.
"""
from django.urls import re_path

from . import consumers

websocket_urlpatterns = [
    re_path(r'ws/detection/(?P<task_id>\w+)/$', consumers.DetectionConsumer.as_asgi()),
]
