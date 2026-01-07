"""
Views for authentication module.
"""
from django.db import models
from django.utils import timezone
from rest_framework import generics, status
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAdminUser
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.token_blacklist.models import OutstandingToken, BlacklistedToken

from core.response import success_response, error_response
from core.permissions import IsOwnerOrAdmin
from .models import User
from .serializers import (
    UserSerializer, UserListSerializer, RegisterSerializer,
    LoginSerializer, ChangePasswordSerializer, ProfileUpdateSerializer,
    AvatarUploadSerializer
)


def get_tokens_for_user(user):
    """Generate JWT tokens for user."""
    refresh = RefreshToken.for_user(user)
    return {
        'refresh': str(refresh),
        'access': str(refresh.access_token),
    }


class RegisterView(APIView):
    """User registration view."""
    permission_classes = [AllowAny]
    
    def post(self, request):
        """Register a new user."""
        serializer = RegisterSerializer(data=request.data)
        
        if not serializer.is_valid():
            return error_response(
                message='Registration failed',
                errors=serializer.errors,
                status_code=status.HTTP_400_BAD_REQUEST
            )
        
        user = serializer.save()
        tokens = get_tokens_for_user(user)
        
        return success_response(
            data={
                'user': UserSerializer(user).data,
                'tokens': tokens
            },
            message='Registration successful',
            status_code=status.HTTP_201_CREATED
        )


class LoginView(APIView):
    """User login view."""
    permission_classes = [AllowAny]
    
    def post(self, request):
        """Authenticate user and return tokens."""
        serializer = LoginSerializer(data=request.data)
        
        if not serializer.is_valid():
            return error_response(
                message='Login failed',
                errors=serializer.errors,
                status_code=status.HTTP_400_BAD_REQUEST
            )
        
        user = serializer.validated_data['user']
        
        # Update last login info
        user.last_login = timezone.now()
        user.last_login_ip = self.get_client_ip(request)
        user.save(update_fields=['last_login', 'last_login_ip'])
        
        tokens = get_tokens_for_user(user)
        
        return success_response(
            data={
                'user': UserSerializer(user).data,
                'tokens': tokens
            },
            message='Login successful'
        )
    
    def get_client_ip(self, request):
        """Get client IP address from request."""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0].strip()
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip


class LogoutView(APIView):
    """User logout view."""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        """Logout user and blacklist refresh token."""
        try:
            refresh_token = request.data.get('refresh')
            if refresh_token:
                token = RefreshToken(refresh_token)
                token.blacklist()
            
            return success_response(message='Logout successful')
        except Exception as e:
            return error_response(
                message='Logout failed',
                errors={'detail': str(e)},
                status_code=status.HTTP_400_BAD_REQUEST
            )


class ProfileView(APIView):
    """User profile view."""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        """Get current user profile."""
        serializer = UserSerializer(request.user)
        return success_response(data=serializer.data)
    
    def put(self, request):
        """Update current user profile."""
        serializer = ProfileUpdateSerializer(
            request.user,
            data=request.data,
            partial=True,
            context={'request': request}
        )
        
        if not serializer.is_valid():
            return error_response(
                message='Profile update failed',
                errors=serializer.errors,
                status_code=status.HTTP_400_BAD_REQUEST
            )
        
        serializer.save()
        return success_response(
            data=UserSerializer(request.user).data,
            message='Profile updated successfully'
        )


class ChangePasswordView(APIView):
    """Change password view."""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        """Change user password."""
        serializer = ChangePasswordSerializer(
            data=request.data,
            context={'request': request}
        )
        
        if not serializer.is_valid():
            return error_response(
                message='Password change failed',
                errors=serializer.errors,
                status_code=status.HTTP_400_BAD_REQUEST
            )
        
        # Set new password
        request.user.set_password(serializer.validated_data['new_password'])
        request.user.save()
        
        # Blacklist all existing tokens
        tokens = OutstandingToken.objects.filter(user=request.user)
        for token in tokens:
            BlacklistedToken.objects.get_or_create(token=token)
        
        return success_response(message='Password changed successfully')


class UploadAvatarView(APIView):
    """Upload avatar view."""
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]
    
    def post(self, request):
        """Upload user avatar."""
        serializer = AvatarUploadSerializer(data=request.data)
        
        if not serializer.is_valid():
            return error_response(
                message='Avatar upload failed',
                errors=serializer.errors,
                status_code=status.HTTP_400_BAD_REQUEST
            )
        
        # Delete old avatar if exists
        if request.user.avatar:
            request.user.avatar.delete(save=False)
        
        request.user.avatar = serializer.validated_data['avatar']
        request.user.save(update_fields=['avatar'])
        
        return success_response(
            data={
                'avatar': request.user.avatar.url if request.user.avatar else None
            },
            message='Avatar uploaded successfully'
        )


class UserListView(generics.ListAPIView):
    """User list view (Admin only)."""
    queryset = User.objects.all().order_by('-created_at')
    serializer_class = UserListSerializer
    permission_classes = [IsAdminUser]
    
    def get_queryset(self):
        """Filter users by query params."""
        queryset = super().get_queryset()
        
        # Filter by status
        status_param = self.request.query_params.get('status')
        if status_param:
            queryset = queryset.filter(status=status_param)
        
        # Filter by user type
        user_type = self.request.query_params.get('user_type')
        if user_type:
            queryset = queryset.filter(user_type=user_type)
        
        # Search
        search = self.request.query_params.get('search')
        if search:
            queryset = queryset.filter(
                models.Q(username__icontains=search) |
                models.Q(email__icontains=search) |
                models.Q(nickname__icontains=search)
            )
        
        return queryset
    
    def list(self, request, *args, **kwargs):
        """Override list to use custom response."""
        response = super().list(request, *args, **kwargs)
        return success_response(
            data=response.data,
            message='Users retrieved successfully'
        )


class UserDetailView(generics.RetrieveUpdateDestroyAPIView):
    """User detail view (Admin only)."""
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAdminUser]
    
    def retrieve(self, request, *args, **kwargs):
        """Get user detail."""
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return success_response(data=serializer.data)
    
    def update(self, request, *args, **kwargs):
        """Update user."""
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(
            instance,
            data=request.data,
            partial=partial
        )
        
        if not serializer.is_valid():
            return error_response(
                message='Update failed',
                errors=serializer.errors,
                status_code=status.HTTP_400_BAD_REQUEST
            )
        
        serializer.save()
        return success_response(
            data=serializer.data,
            message='User updated successfully'
        )
    
    def destroy(self, request, *args, **kwargs):
        """Delete user (soft delete by setting status)."""
        instance = self.get_object()
        instance.status = 'banned'
        instance.is_active = False
        instance.save()
        
        return success_response(message='User deleted successfully')
class ChangePasswordView(APIView):
    """Change password view."""
    permission_classes = [IsAuthenticated]
    
    def put(self, request):
        # TODO: Implement in Task 4
        pass


class UploadAvatarView(APIView):
    """Upload avatar view."""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        # TODO: Implement in Task 4
        pass


class UserListView(generics.ListCreateAPIView):
    """User list view (Admin only)."""
    # TODO: Implement in Task 4
    pass


class UserDetailView(generics.RetrieveUpdateDestroyAPIView):
    """User detail view (Admin only)."""
    # TODO: Implement in Task 4
    pass
