from app import db
from app.models.user import User
from app.utils.validators import validate_email, validate_password

class AuthService:
    """Service for authentication business logic"""
    
    @staticmethod
    def register_user(username: str, email: str, password: str) -> tuple:
        """
        Register a new user
        
        Args:
            username: Username
            email: Email address
            password: Password
        
        Returns:
            Tuple of (success: bool, user: User or None, error: str or None)
        """
        # Validate email
        is_valid, error = validate_email(email)
        if not is_valid:
            return False, None, error
        
        # Validate password
        is_valid, error = validate_password(password)
        if not is_valid:
            return False, None, error
        
        # Check if username already exists
        if User.query.filter_by(username=username).first():
            return False, None, "Username already exists"
        
        # Check if email already exists
        if User.query.filter_by(email=email).first():
            return False, None, "Email already exists"
        
        # Create new user
        try:
            user = User(username=username, email=email)
            user.set_password(password)
            db.session.add(user)
            db.session.commit()
            return True, user, None
        except Exception as e:
            db.session.rollback()
            return False, None, f"Error creating user: {str(e)}"
    
    @staticmethod
    def authenticate_user(username: str, password: str) -> tuple:
        """
        Authenticate a user
        
        Args:
            username: Username or email
            password: Password
        
        Returns:
            Tuple of (success: bool, user: User or None, error: str or None)
        """
        if not username or not password:
            return False, None, "Username and password are required"
        
        # Try to find user by username or email
        user = User.query.filter(
            (User.username == username) | (User.email == username)
        ).first()
        
        if not user:
            return False, None, "Invalid username or password"
        
        if not user.check_password(password):
            return False, None, "Invalid username or password"
        
        return True, user, None
    
    @staticmethod
    def get_user_by_id(user_id: int) -> User:
        """Get user by ID"""
        return User.query.get(user_id)

