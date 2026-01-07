"""
Custom exception handler for REST framework.
"""
import logging

from django.core.exceptions import PermissionDenied
from django.http import Http404
from rest_framework import status
from rest_framework.exceptions import APIException
from rest_framework.response import Response
from rest_framework.views import exception_handler

logger = logging.getLogger(__name__)


def custom_exception_handler(exc, context):
    """
    Custom exception handler that returns consistent JSON responses.
    """
    # Call REST framework's default exception handler first
    response = exception_handler(exc, context)
    
    if response is not None:
        # Customize the response format
        custom_response_data = {
            'code': response.status_code,
            'message': get_error_message(exc),
            'errors': response.data if isinstance(response.data, dict) else {'detail': response.data}
        }
        response.data = custom_response_data
        return response
    
    # Handle Django's built-in exceptions
    if isinstance(exc, Http404):
        data = {
            'code': status.HTTP_404_NOT_FOUND,
            'message': 'Resource not found',
            'errors': {'detail': str(exc)}
        }
        return Response(data, status=status.HTTP_404_NOT_FOUND)
    
    if isinstance(exc, PermissionDenied):
        data = {
            'code': status.HTTP_403_FORBIDDEN,
            'message': 'Permission denied',
            'errors': {'detail': str(exc)}
        }
        return Response(data, status=status.HTTP_403_FORBIDDEN)
    
    # Handle unexpected exceptions
    logger.error(f"Unexpected error: {exc}", exc_info=True)
    data = {
        'code': status.HTTP_500_INTERNAL_SERVER_ERROR,
        'message': 'Internal server error',
        'errors': {'detail': 'An unexpected error occurred'}
    }
    return Response(data, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


def get_error_message(exc):
    """
    Extract a human-readable error message from the exception.
    """
    if hasattr(exc, 'detail'):
        if isinstance(exc.detail, str):
            return exc.detail
        if isinstance(exc.detail, dict):
            # Get the first error message
            for key, value in exc.detail.items():
                if isinstance(value, list):
                    return str(value[0])
                return str(value)
    return str(exc)


class BusinessException(APIException):
    """
    Custom business exception for application-specific errors.
    """
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = 'A business error occurred'
    default_code = 'business_error'
    
    def __init__(self, detail=None, code=None, status_code=None):
        if status_code is not None:
            self.status_code = status_code
        super().__init__(detail, code)


class ValidationException(BusinessException):
    """
    Exception for validation errors.
    """
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = 'Validation error'
    default_code = 'validation_error'


class AuthenticationException(BusinessException):
    """
    Exception for authentication errors.
    """
    status_code = status.HTTP_401_UNAUTHORIZED
    default_detail = 'Authentication failed'
    default_code = 'authentication_error'


class PermissionException(BusinessException):
    """
    Exception for permission errors.
    """
    status_code = status.HTTP_403_FORBIDDEN
    default_detail = 'Permission denied'
    default_code = 'permission_error'


class NotFoundException(BusinessException):
    """
    Exception for resource not found errors.
    """
    status_code = status.HTTP_404_NOT_FOUND
    default_detail = 'Resource not found'
    default_code = 'not_found'
