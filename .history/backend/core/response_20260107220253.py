"""
Custom response wrapper for consistent API responses.
"""
from rest_framework.response import Response
from rest_framework import status


class APIResponse(Response):
    """
    Custom response class that wraps data in a consistent format.
    
    Response format:
    {
        "code": 200,
        "message": "Success",
        "data": {...}
    }
    """
    
    def __init__(self, data=None, code=None, message='Success', 
                 status_code=None, headers=None, **kwargs):
        
        # Determine status code
        if status_code is None:
            status_code = status.HTTP_200_OK
        
        if code is None:
            code = status_code
        
        # Build response data
        response_data = {
            'code': code,
            'message': message,
            'data': data
        }
        
        super().__init__(data=response_data, status=status_code, headers=headers, **kwargs)


def success_response(data=None, message='Success', status_code=status.HTTP_200_OK):
    """
    Return a successful response.
    """
    return APIResponse(
        data=data,
        message=message,
        status_code=status_code
    )


def error_response(message='Error', errors=None, status_code=status.HTTP_400_BAD_REQUEST):
    """
    Return an error response.
    """
    return Response(
        data={
            'code': status_code,
            'message': message,
            'errors': errors or {}
        },
        status=status_code
    )


def created_response(data=None, message='Created successfully'):
    """
    Return a 201 Created response.
    """
    return APIResponse(
        data=data,
        message=message,
        status_code=status.HTTP_201_CREATED
    )


def deleted_response(message='Deleted successfully'):
    """
    Return a 204 No Content response for deletion.
    """
    return Response(status=status.HTTP_204_NO_CONTENT)


def paginated_response(data, total, page, page_size, message='Success'):
    """
    Return a paginated response.
    """
    return APIResponse(
        data={
            'items': data,
            'total': total,
            'page': page,
            'page_size': page_size,
            'total_pages': (total + page_size - 1) // page_size
        },
        message=message,
        status_code=status.HTTP_200_OK
    )
