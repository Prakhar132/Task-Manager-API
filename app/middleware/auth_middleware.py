from flask_jwt_extended import get_jwt_identity

def get_current_user_id():
    """Get current authenticated user ID from JWT token"""
    try:
        return get_jwt_identity()
    except Exception:
        return None

