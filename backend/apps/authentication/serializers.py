"""
Serializers for authentication module.
"""
from django.contrib.auth import authenticate
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken

from .models import User


class UserSerializer(serializers.ModelSerializer):
    """User serializer for basic user information."""
    
    class Meta:
        model = User
        fields = [
            'id', 'username', 'email', 'nickname', 'phone',
            'avatar', 'gender', 'address', 'bio', 'company',
            'user_type', 'status', 'is_active',
            'date_joined', 'last_login', 'created_at'
        ]
        read_only_fields = [
            'id', 'username', 'user_type', 'status', 
            'is_active', 'date_joined', 'last_login', 'created_at'
        ]


class UserListSerializer(serializers.ModelSerializer):
    """Simplified user serializer for list views."""
    
    class Meta:
        model = User
        fields = [
            'id', 'username', 'email', 'nickname', 'avatar',
            'user_type', 'status', 'is_active', 'created_at'
        ]


class RegisterSerializer(serializers.ModelSerializer):
    """User registration serializer."""
    
    password = serializers.CharField(
        write_only=True,
        required=True,
        validators=[validate_password],
        style={'input_type': 'password'}
    )
    password_confirm = serializers.CharField(
        write_only=True,
        required=True,
        style={'input_type': 'password'}
    )
    
    class Meta:
        model = User
        fields = [
            'username', 'email', 'password', 'password_confirm',
            'nickname', 'phone'
        ]
        extra_kwargs = {
            'email': {'required': True},
            'nickname': {'required': False},
            'phone': {'required': False},
        }
    
    def validate(self, attrs):
        """Validate password confirmation."""
        if attrs['password'] != attrs['password_confirm']:
            raise serializers.ValidationError({
                'password_confirm': 'Passwords do not match.'
            })
        return attrs
    
    def validate_email(self, value):
        """Validate email uniqueness."""
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError('Email already registered.')
        return value
    
    def validate_username(self, value):
        """Validate username."""
        if len(value) < 3:
            raise serializers.ValidationError(
                'Username must be at least 3 characters.'
            )
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError('Username already taken.')
        return value
    
    def create(self, validated_data):
        """Create user with encrypted password."""
        validated_data.pop('password_confirm')
        password = validated_data.pop('password')
        
        user = User.objects.create(**validated_data)
        user.set_password(password)
        user.save()
        
        return user


class LoginSerializer(serializers.Serializer):
    """User login serializer."""
    
    username = serializers.CharField(required=True)
    password = serializers.CharField(
        required=True,
        write_only=True,
        style={'input_type': 'password'}
    )
    
    def validate(self, attrs):
        """Validate user credentials."""
        username = attrs.get('username')
        password = attrs.get('password')
        
        # Try to authenticate with username or email
        user = authenticate(username=username, password=password)
        
        if not user:
            # Try email login
            try:
                user_obj = User.objects.get(email=username)
                user = authenticate(
                    username=user_obj.username, 
                    password=password
                )
            except User.DoesNotExist:
                pass
        
        if not user:
            raise serializers.ValidationError({
                'detail': 'Invalid credentials.'
            })
        
        if not user.is_active:
            raise serializers.ValidationError({
                'detail': 'User account is disabled.'
            })
        
        if user.status == 'banned':
            raise serializers.ValidationError({
                'detail': 'User account is banned.'
            })
        
        attrs['user'] = user
        return attrs


class TokenSerializer(serializers.Serializer):
    """Token response serializer."""
    
    access = serializers.CharField(read_only=True)
    refresh = serializers.CharField(read_only=True)
    user = UserSerializer(read_only=True)


class ChangePasswordSerializer(serializers.Serializer):
    """Change password serializer."""
    
    old_password = serializers.CharField(
        required=True,
        write_only=True,
        style={'input_type': 'password'}
    )
    new_password = serializers.CharField(
        required=True,
        write_only=True,
        validators=[validate_password],
        style={'input_type': 'password'}
    )
    new_password_confirm = serializers.CharField(
        required=True,
        write_only=True,
        style={'input_type': 'password'}
    )
    
    def validate(self, attrs):
        """Validate passwords."""
        if attrs['new_password'] != attrs['new_password_confirm']:
            raise serializers.ValidationError({
                'new_password_confirm': 'Passwords do not match.'
            })
        return attrs
    
    def validate_old_password(self, value):
        """Validate old password."""
        user = self.context['request'].user
        if not user.check_password(value):
            raise serializers.ValidationError('Invalid old password.')
        return value


class ProfileUpdateSerializer(serializers.ModelSerializer):
    """Profile update serializer."""
    
    class Meta:
        model = User
        fields = [
            'nickname', 'email', 'phone', 'gender',
            'address', 'bio', 'company'
        ]
        extra_kwargs = {
            'email': {'required': False},
        }
    
    def validate_email(self, value):
        """Validate email uniqueness for update."""
        user = self.context['request'].user
        if User.objects.filter(email=value).exclude(pk=user.pk).exists():
            raise serializers.ValidationError('Email already in use.')
        return value


class AvatarUploadSerializer(serializers.Serializer):
    """Avatar upload serializer."""
    
    avatar = serializers.ImageField(required=True)
    
    def validate_avatar(self, value):
        """Validate avatar file."""
        # Max 5MB
        if value.size > 5 * 1024 * 1024:
            raise serializers.ValidationError(
                'Image file too large (max 5MB).'
            )
        
        # Check content type
        allowed_types = ['image/jpeg', 'image/png', 'image/gif', 'image/webp']
        if value.content_type not in allowed_types:
            raise serializers.ValidationError(
                'Invalid image type. Allowed: JPEG, PNG, GIF, WebP.'
            )
        
        return value
