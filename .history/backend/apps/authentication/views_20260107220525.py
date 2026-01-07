"""
Views for authentication module.
"""
from rest_framework import generics, status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.views import APIView

from core.response import success_response, error_response


class LoginView(APIView):
    """User login view."""
    permission_classes = [AllowAny]
    
    def post(self, request):
        # TODO: Implement in Task 4
        pass


class RegisterView(APIView):
    """User registration view."""
    permission_classes = [AllowAny]
    
    def post(self, request):
        # TODO: Implement in Task 4
        pass


class LogoutView(APIView):
    """User logout view."""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        # TODO: Implement in Task 4
        pass


class ProfileView(APIView):
    """User profile view."""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        # TODO: Implement in Task 4
        pass
    
    def put(self, request):
        # TODO: Implement in Task 4
        pass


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
