"""
Views for detection module.
"""
from rest_framework import generics, status
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

from core.response import success_response, error_response
from core.pagination import StandardResultsSetPagination
from services.file_service import FileUploadService
from .models import DetectionTask, VideoDetectionSegment
from .serializers import (
    DetectionTaskSerializer, DetectionTaskListSerializer,
    VideoDetectionSegmentSerializer, FileUploadSerializer,
    ImageUploadSerializer, VideoUploadSerializer, TaskResultSerializer
)


class FileUploadView(APIView):
    """Handle file upload for detection."""
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]
    
    def post(self, request):
        """Upload a file (image or video) for detection."""
        serializer = FileUploadSerializer(data=request.data)
        
        if not serializer.is_valid():
            return error_response(
                message='Upload failed',
                errors=serializer.errors,
                status_code=status.HTTP_400_BAD_REQUEST
            )
        
        file = serializer.validated_data['file']
        task_name = serializer.validated_data.get('task_name') or file.name
        confidence_threshold = serializer.validated_data.get('confidence_threshold', 0.5)
        
        # Determine detection type
        detection_type = serializer.get_detection_type(file)
        
        # Save file
        file_info = FileUploadService.save_uploaded_file(file, subfolder=detection_type)
        
        # Create detection task
        task = DetectionTask.objects.create(
            user=request.user,
            task_name=task_name,
            detection_type=detection_type,
            status='pending',
            input_file=file_info['path'],
            input_file_name=file_info['original_name'],
            input_file_size=file_info['size'],
            confidence_threshold=confidence_threshold,
        )
        
        return success_response(
            data=DetectionTaskSerializer(task).data,
            message=f'{detection_type.capitalize()} uploaded successfully',
            status_code=status.HTTP_201_CREATED
        )


class ImageUploadView(APIView):
    """Handle image upload specifically."""
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]
    
    def post(self, request):
        """Upload an image for detection."""
        serializer = ImageUploadSerializer(data=request.data)
        
        if not serializer.is_valid():
            return error_response(
                message='Image upload failed',
                errors=serializer.errors,
                status_code=status.HTTP_400_BAD_REQUEST
            )
        
        file = serializer.validated_data['file']
        task_name = serializer.validated_data.get('task_name') or file.name
        confidence_threshold = serializer.validated_data.get('confidence_threshold', 0.5)
        
        # Save file
        file_info = FileUploadService.save_uploaded_file(file, subfolder='image')
        
        # Create detection task
        task = DetectionTask.objects.create(
            user=request.user,
            task_name=task_name,
            detection_type='image',
            status='pending',
            input_file=file_info['path'],
            input_file_name=file_info['original_name'],
            input_file_size=file_info['size'],
            confidence_threshold=confidence_threshold,
        )
        
        return success_response(
            data=DetectionTaskSerializer(task).data,
            message='Image uploaded successfully',
            status_code=status.HTTP_201_CREATED
        )


class VideoUploadView(APIView):
    """Handle video upload specifically."""
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]
    
    def post(self, request):
        """Upload a video for detection."""
        serializer = VideoUploadSerializer(data=request.data)
        
        if not serializer.is_valid():
            return error_response(
                message='Video upload failed',
                errors=serializer.errors,
                status_code=status.HTTP_400_BAD_REQUEST
            )
        
        file = serializer.validated_data['file']
        task_name = serializer.validated_data.get('task_name') or file.name
        confidence_threshold = serializer.validated_data.get('confidence_threshold', 0.5)
        
        # Save file
        file_info = FileUploadService.save_uploaded_file(file, subfolder='video')
        
        # Create detection task
        task = DetectionTask.objects.create(
            user=request.user,
            task_name=task_name,
            detection_type='video',
            status='pending',
            input_file=file_info['path'],
            input_file_name=file_info['original_name'],
            input_file_size=file_info['size'],
            confidence_threshold=confidence_threshold,
        )
        
        return success_response(
            data=DetectionTaskSerializer(task).data,
            message='Video uploaded successfully',
            status_code=status.HTTP_201_CREATED
        )


class TaskListView(generics.ListAPIView):
    """List all detection tasks for current user."""
    permission_classes = [IsAuthenticated]
    serializer_class = DetectionTaskListSerializer
    pagination_class = StandardResultsSetPagination
    
    def get_queryset(self):
        """Get tasks for current user with optional filters."""
        queryset = DetectionTask.objects.filter(user=self.request.user)
        
        # Filter by status
        status_param = self.request.query_params.get('status')
        if status_param:
            queryset = queryset.filter(status=status_param)
        
        # Filter by detection type
        detection_type = self.request.query_params.get('type')
        if detection_type:
            queryset = queryset.filter(detection_type=detection_type)
        
        # Search by task name
        search = self.request.query_params.get('search')
        if search:
            queryset = queryset.filter(task_name__icontains=search)
        
        return queryset.order_by('-created_at')
    
    def list(self, request, *args, **kwargs):
        """Override list to use custom response."""
        response = super().list(request, *args, **kwargs)
        return success_response(
            data=response.data,
            message='Tasks retrieved successfully'
        )


class TaskDetailView(generics.RetrieveDestroyAPIView):
    """Retrieve or delete a detection task."""
    permission_classes = [IsAuthenticated]
    serializer_class = DetectionTaskSerializer
    
    def get_queryset(self):
        """Get tasks for current user."""
        return DetectionTask.objects.filter(user=self.request.user)
    
    def retrieve(self, request, *args, **kwargs):
        """Get task detail."""
        instance = self.get_object()
        serializer = TaskResultSerializer(instance)
        return success_response(data=serializer.data)
    
    def destroy(self, request, *args, **kwargs):
        """Delete task and associated files."""
        instance = self.get_object()
        
        # Delete associated files
        if instance.input_file:
            FileUploadService.delete_file(instance.input_file.name)
        if instance.output_file:
            FileUploadService.delete_file(instance.output_file.name)
        
        # Delete segments
        instance.segments.all().delete()
        
        # Delete task
        instance.delete()
        
        return success_response(message='Task deleted successfully')


class ImageDetectionView(APIView):
    """Handle image detection requests."""
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]
    
    def post(self, request):
        """Upload image and start detection (combined endpoint)."""
        serializer = ImageUploadSerializer(data=request.data)
        
        if not serializer.is_valid():
            return error_response(
                message='Image detection failed',
                errors=serializer.errors,
                status_code=status.HTTP_400_BAD_REQUEST
            )
        
        file = serializer.validated_data['file']
        task_name = serializer.validated_data.get('task_name') or file.name
        confidence_threshold = serializer.validated_data.get('confidence_threshold', 0.5)
        
        # Save file
        file_info = FileUploadService.save_uploaded_file(file, subfolder='image')
        
        # Create detection task
        task = DetectionTask.objects.create(
            user=request.user,
            task_name=task_name,
            detection_type='image',
            status='pending',
            input_file=file_info['path'],
            input_file_name=file_info['original_name'],
            input_file_size=file_info['size'],
            confidence_threshold=confidence_threshold,
        )
        
        # TODO: Trigger async detection in Task 7
        # For now, return the task info
        
        return success_response(
            data=DetectionTaskSerializer(task).data,
            message='Image detection task created',
            status_code=status.HTTP_201_CREATED
        )


class VideoDetectionView(APIView):
    """Handle video detection requests."""
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]
    
    def post(self, request):
        """Upload video and start detection (combined endpoint)."""
        serializer = VideoUploadSerializer(data=request.data)
        
        if not serializer.is_valid():
            return error_response(
                message='Video detection failed',
                errors=serializer.errors,
                status_code=status.HTTP_400_BAD_REQUEST
            )
        
        file = serializer.validated_data['file']
        task_name = serializer.validated_data.get('task_name') or file.name
        confidence_threshold = serializer.validated_data.get('confidence_threshold', 0.5)
        
        # Save file
        file_info = FileUploadService.save_uploaded_file(file, subfolder='video')
        
        # Create detection task
        task = DetectionTask.objects.create(
            user=request.user,
            task_name=task_name,
            detection_type='video',
            status='pending',
            input_file=file_info['path'],
            input_file_name=file_info['original_name'],
            input_file_size=file_info['size'],
            confidence_threshold=confidence_threshold,
        )
        
        # TODO: Trigger async detection in Task 8
        # For now, return the task info
        
        return success_response(
            data=DetectionTaskSerializer(task).data,
            message='Video detection task created',
            status_code=status.HTTP_201_CREATED
        )


class TaskResultView(APIView):
    """Get detection task result."""
    permission_classes = [IsAuthenticated]
    
    def get(self, request, pk):
        """Get task result by ID."""
        try:
            task = DetectionTask.objects.get(pk=pk, user=request.user)
        except DetectionTask.DoesNotExist:
            return error_response(
                message='Task not found',
                status_code=status.HTTP_404_NOT_FOUND
            )
        
        serializer = TaskResultSerializer(task)
        return success_response(data=serializer.data)


class TaskSegmentsView(APIView):
    """Get video detection segments."""
    permission_classes = [IsAuthenticated]
    
    def get(self, request, pk):
        """Get segments for a video detection task."""
        try:
            task = DetectionTask.objects.get(pk=pk, user=request.user)
        except DetectionTask.DoesNotExist:
            return error_response(
                message='Task not found',
                status_code=status.HTTP_404_NOT_FOUND
            )
        
        if task.detection_type != 'video':
            return error_response(
                message='Segments only available for video detection tasks',
                status_code=status.HTTP_400_BAD_REQUEST
            )
        
        segments = task.segments.all().order_by('segment_index')
        serializer = VideoDetectionSegmentSerializer(segments, many=True)
        
        return success_response(
            data={
                'task_id': task.id,
                'task_name': task.task_name,
                'total_segments': segments.count(),
                'segments': serializer.data
            }
        )


class TaskCancelView(APIView):
    """Cancel a pending or processing task."""
    permission_classes = [IsAuthenticated]
    
    def post(self, request, pk):
        """Cancel a task."""
        try:
            task = DetectionTask.objects.get(pk=pk, user=request.user)
        except DetectionTask.DoesNotExist:
            return error_response(
                message='Task not found',
                status_code=status.HTTP_404_NOT_FOUND
            )
        
        if task.status not in ['pending', 'processing']:
            return error_response(
                message=f'Cannot cancel task with status: {task.status}',
                status_code=status.HTTP_400_BAD_REQUEST
            )
        
        task.status = 'cancelled'
        task.save()
        
        return success_response(
            data=DetectionTaskSerializer(task).data,
            message='Task cancelled successfully'
        )

