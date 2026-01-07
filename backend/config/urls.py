"""
URL configuration for Smoke Detection System.

API Endpoints:
    /api/v1/auth/       - Authentication endpoints
    /api/v1/detection/  - Detection service endpoints
    /api/v1/cameras/    - Camera management endpoints
    /api/v1/analytics/  - Analytics endpoints
    /swagger/           - Swagger API documentation
    /redoc/             - ReDoc API documentation
"""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from drf_yasg import openapi
from drf_yasg.views import get_schema_view
from rest_framework import permissions

# Swagger schema configuration
schema_view = get_schema_view(
    openapi.Info(
        title="Smoke Detection API",
        default_version='v1',
        description="API for Smoke Detection System based on YOLOv8",
        terms_of_service="https://www.example.com/terms/",
        contact=openapi.Contact(email="support@example.com"),
        license=openapi.License(name="MIT License"),
    ),
    public=True,
    permission_classes=[permissions.AllowAny],
)

urlpatterns = [
    # Admin site
    path('admin/', admin.site.urls),
    
    # API endpoints
    path('api/v1/auth/', include('apps.authentication.urls')),
    path('api/v1/detection/', include('apps.detection.urls')),
    path('api/v1/cameras/', include('apps.camera.urls')),
    path('api/v1/analytics/', include('apps.analytics.urls')),
    
    # API Documentation
    path('swagger<format>/', schema_view.without_ui(cache_timeout=0), name='schema-json'),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
