"""
URL configuration for detection module.
"""
from django.urls import path

from . import views

app_name = 'detection'

urlpatterns = [
    # File Upload
    path('upload/', views.FileUploadView.as_view(), name='file_upload'),
    path('upload/image/', views.ImageUploadView.as_view(), name='image_upload'),
    path('upload/video/', views.VideoUploadView.as_view(), name='video_upload'),
    
    # Detection Tasks
    path('tasks/', views.TaskListView.as_view(), name='task_list'),
    path('tasks/<int:pk>/', views.TaskDetailView.as_view(), name='task_detail'),
    path('tasks/<int:pk>/cancel/', views.TaskCancelView.as_view(), name='task_cancel'),
    
    # Image Detection
    path('image/', views.ImageDetectionView.as_view(), name='image_detection'),
    
    # Video Detection
    path('video/', views.VideoDetectionView.as_view(), name='video_detection'),
    
    # Task Results
    path('tasks/<int:pk>/result/', views.TaskResultView.as_view(), name='task_result'),
    path('tasks/<int:pk>/segments/', views.TaskSegmentsView.as_view(), name='task_segments'),
]
