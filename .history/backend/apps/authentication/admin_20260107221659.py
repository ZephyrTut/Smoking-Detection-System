"""
Admin configuration for authentication module.
"""
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """Custom User admin."""
    
    list_display = [
        'username', 'email', 'nickname', 'phone', 
        'user_type', 'status', 'is_active', 'created_at'
    ]
    list_filter = ['user_type', 'status', 'is_active', 'gender', 'created_at']
    search_fields = ['username', 'email', 'nickname', 'phone']
    ordering = ['-created_at']
    
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal Info', {'fields': (
            'nickname', 'email', 'phone', 'avatar', 
            'gender', 'address', 'bio', 'company'
        )}),
        ('Permissions', {'fields': (
            'is_active', 'is_staff', 'is_superuser',
            'user_type', 'status', 'groups', 'user_permissions'
        )}),
        ('Important dates', {'fields': ('last_login', 'date_joined', 'last_login_ip')}),
    )
    
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'password1', 'password2', 'email', 'user_type'),
        }),
    )
    
    readonly_fields = ['last_login', 'date_joined', 'created_at', 'updated_at']
