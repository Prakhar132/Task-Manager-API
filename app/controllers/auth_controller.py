from flask_jwt_extended import create_access_token
from app.services.auth_service import AuthService

class AuthController:
    """Controller for authentication endpoints"""
    
    @staticmethod
    def register(data: dict) -> tuple:
        """
        Handle user registration
        
        Args:
            data: Request data containing username, email, password
        
        Returns:
            Tuple of (response_dict, status_code)
        """
        username = data.get('username', '').strip()
        email = data.get('email', '').strip()
        password = data.get('password', '')
        
        if not username:
            return {'message': 'Username is required'}, 400
        
        success, user, error = AuthService.register_user(username, email, password)
        
        if not success:
            return {'message': error}, 400
        
        return {
            'message': 'User registered successfully',
            'user': user.to_dict()
        }, 201
    
    @staticmethod
    def login(data: dict) -> tuple:
        """
        Handle user login
        
        Args:
            data: Request data containing username/email and password
        
        Returns:
            Tuple of (response_dict, status_code)
        """
        username = data.get('username', '').strip()
        password = data.get('password', '')
        
        success, user, error = AuthService.authenticate_user(username, password)
        
        if not success:
            return {'message': error}, 401
        
        # Create JWT token
        # Some JWT backends require the subject/identity ("sub") to be a string,
        # so we store the user id as a string in the token.
        access_token = create_access_token(identity=str(user.id))
        
        return {
            'message': 'Login successful',
            'access_token': access_token,
            'user': user.to_dict()
        }, 200

