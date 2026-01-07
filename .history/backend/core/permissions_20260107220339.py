"""
Custom permission classes for REST framework.
"""
from rest_framework.permissions import BasePermission


class IsAdmin(BasePermission):
    """
    Permission class that only allows admin users.
    """
    message = 'Admin privileges required.'
    
    def has_permission(self, request, view):
        return bool(
            request.user and 
            request.user.is_authenticated and 
            request.user.user_type == 'admin'
        )


class IsOwnerOrAdmin(BasePermission):
    """
    Permission class that allows owners or admin users.
    """
    message = 'You must be the owner or an admin to perform this action.'
    
    def has_object_permission(self, request, view, obj):
        # Admin has full access
        if request.user.user_type == 'admin':
            return True
        
        # Check if user is the owner
        if hasattr(obj, 'user'):
            return obj.user == request.user
        if hasattr(obj, 'user_id'):
            return obj.user_id == request.user.id
        
        return False


class IsActiveUser(BasePermission):
    """
    Permission class that only allows active users.
    """
    message = 'Your account is disabled.'
    
    def has_permission(self, request, view):
        return bool(
            request.user and 
            request.user.is_authenticated and 
            request.user.status == '0'  # '0' means active
        )
