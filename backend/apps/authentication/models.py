"""
User model for authentication module.
"""
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    Custom User model extending Django's AbstractUser.
    
    Adds additional fields for user profile and status management.
    """
    
    # Gender choices
    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other'),
    ]
    
    # User type choices
    USER_TYPE_CHOICES = [
        ('user', 'User'),
        ('admin', 'Admin'),
    ]
    
    # Status choices
    STATUS_CHOICES = [
        ('0', 'Active'),
        ('1', 'Disabled'),
    ]
    
    # Profile fields
    phone = models.CharField(
        max_length=11, 
        blank=True, 
        null=True,
        verbose_name='Phone Number'
    )
    avatar = models.ImageField(
        upload_to='avatars/', 
        blank=True, 
        null=True,
        verbose_name='Avatar'
    )
    nickname = models.CharField(
        max_length=50, 
        blank=True, 
        null=True,
        verbose_name='Nickname'
    )
    address = models.CharField(
        max_length=200, 
        blank=True, 
        null=True,
        verbose_name='Address'
    )
    gender = models.CharField(
        max_length=10, 
        choices=GENDER_CHOICES,
        blank=True, 
        null=True,
        verbose_name='Gender'
    )
    bio = models.TextField(
        blank=True, 
        null=True,
        verbose_name='Bio'
    )
    company = models.CharField(
        max_length=100, 
        blank=True, 
        null=True,
        verbose_name='Company'
    )
    
    # Status fields
    status = models.CharField(
        max_length=1,
        choices=STATUS_CHOICES,
        default='0',
        verbose_name='Status'
    )
    user_type = models.CharField(
        max_length=10,
        choices=USER_TYPE_CHOICES,
        default='user',
        verbose_name='User Type'
    )
    last_login_ip = models.GenericIPAddressField(
        blank=True, 
        null=True,
        verbose_name='Last Login IP'
    )
    
    # Timestamps
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Created At'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Updated At'
    )
    
    class Meta:
        db_table = 'users'
        verbose_name = 'User'
        verbose_name_plural = 'Users'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.username
    
    @property
    def is_admin(self):
        """Check if user is admin."""
        return self.user_type == 'admin'
    
    @property
    def is_active_user(self):
        """Check if user account is active."""
        return self.status == '0'
    
    @property
    def display_name(self):
        """Get display name (nickname or username)."""
        return self.nickname or self.username
