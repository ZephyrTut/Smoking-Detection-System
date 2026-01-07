"""
URL configuration for analytics module.
"""
from django.urls import path

from . import views

app_name = 'analytics'

urlpatterns = [
    # Overview Statistics
    path('overview/', views.OverviewStatsView.as_view(), name='overview'),
    
    # Task Statistics
    path('tasks/', views.TaskStatsView.as_view(), name='task_stats'),
    path('tasks/trend/', views.TaskTrendView.as_view(), name='task_trend'),
    
    # User Statistics
    path('users/', views.UserStatsView.as_view(), name='user_stats'),
    path('users/ranking/', views.UserRankingView.as_view(), name='user_ranking'),
    
    # Camera Statistics
    path('cameras/', views.CameraStatsView.as_view(), name='camera_stats'),
    
    # Detection Statistics
    path('detections/', views.DetectionStatsView.as_view(), name='detection_stats'),
    path('detections/distribution/', views.DetectionDistributionView.as_view(), name='detection_distribution'),
    
    # Export
    path('export/', views.ExportDataView.as_view(), name='export_data'),
]
