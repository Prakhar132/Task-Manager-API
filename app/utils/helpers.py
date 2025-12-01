from typing import Tuple, List
from sqlalchemy.orm import Query

def paginate_query(query: Query, page: int = 1, per_page: int = 10) -> Tuple[List, dict]:
    """
    Paginate a SQLAlchemy query
    
    Args:
        query: SQLAlchemy query object
        page: Page number (1-indexed)
        per_page: Number of items per page
    
    Returns:
        Tuple of (items, pagination_info)
    """
    if page < 1:
        page = 1
    if per_page < 1:
        per_page = 10
    if per_page > 100:
        per_page = 100  # Limit max items per page
    
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    
    pagination_info = {
        'page': page,
        'per_page': per_page,
        'total': pagination.total,
        'pages': pagination.pages,
        'has_next': pagination.has_next,
        'has_prev': pagination.has_prev
    }
    
    return pagination.items, pagination_info

