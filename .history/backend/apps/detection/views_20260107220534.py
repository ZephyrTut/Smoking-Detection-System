"""
Views for detection module.
"""
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

from core.response import success_response, error_response


class TaskListView(generics.ListAPIView):
    """List all detection tasks for current user."""
    permission_classes = [IsAuthenticated]
    # TODO: Implement in Task 7/8
    pass


class TaskDetailView(generics.RetrieveDestroyAPIView):
    """Retrieve or delete a detection task."""
    permission_classes = [IsAuthenticated]
    # TODO: Implement in Task 7/8
    pass


class ImageDetectionView(APIView):
    """Handle image detection requests."""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        # TODO: Implement in Task 7
        pass


class VideoDetectionView(APIView):
    """Handle video detection requests."""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        # TODO: Implement in Task 8
        pass


class TaskResultView(APIView):
    """Get detection task result."""
    permission_classes = [IsAuthenticated]
    
    def get(self, request, pk):
        # TODO: Implement in Task 7/8
        pass


class TaskSegmentsView(APIView):
    """Get video detection segments."""
    permission_classes = [IsAuthenticated]
    
    def get(self, request, pk):
        # TODO: Implement in Task 8
        pass
