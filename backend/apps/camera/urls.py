"""
URL configuration for camera module.
"""
from django.urls import path

from . import views

app_name = 'camera'

urlpatterns = [
    # Camera CRUD
    path('', views.CameraListView.as_view(), name='camera_list'),
    path('<int:pk>/', views.CameraDetailView.as_view(), name='camera_detail'),
    
    # Camera Status Management
    path('<int:pk>/toggle-active/', views.ToggleActiveView.as_view(), name='toggle_active'),
    path('<int:pk>/toggle-online/', views.ToggleOnlineView.as_view(), name='toggle_online'),
    path('<int:pk>/refresh-status/', views.RefreshStatusView.as_view(), name='refresh_status'),
    path('<int:pk>/test-connection/', views.TestConnectionView.as_view(), name='test_connection'),
    
    # Real-time Detection
    path('<int:pk>/start-detection/', views.StartDetectionView.as_view(), name='start_detection'),
    path('<int:pk>/stop-detection/', views.StopDetectionView.as_view(), name='stop_detection'),
    path('<int:pk>/detection-status/', views.DetectionStatusView.as_view(), name='detection_status'),
    
    # Batch Operations
    path('batch-operation/', views.BatchOperationView.as_view(), name='batch_operation'),
]
