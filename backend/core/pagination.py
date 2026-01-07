"""
Custom pagination classes for REST framework.
"""
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response


class StandardPagination(PageNumberPagination):
    """
    Standard pagination with customizable page size.
    """
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100
    page_query_param = 'page'
    
    def get_paginated_response(self, data):
        return Response({
            'code': 200,
            'message': 'Success',
            'data': {
                'items': data,
                'total': self.page.paginator.count,
                'page': self.page.number,
                'page_size': self.get_page_size(self.request),
                'total_pages': self.page.paginator.num_pages,
            }
        })


class LargePagination(StandardPagination):
    """
    Pagination for large datasets.
    """
    page_size = 50
    max_page_size = 500


class SmallPagination(StandardPagination):
    """
    Pagination for small datasets.
    """
    page_size = 5
    max_page_size = 20
