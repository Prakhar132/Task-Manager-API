from flask_restx import Namespace, Resource, fields
from app.controllers.auth_controller import AuthController

# Create namespace
auth_ns = Namespace('auth', description='Authentication operations')

# Request/Response models for Swagger
register_model = auth_ns.model('Register', {
    'username': fields.String(required=True, description='Username'),
    'email': fields.String(required=True, description='Email address'),
    'password': fields.String(required=True, description='Password')
})

login_model = auth_ns.model('Login', {
    'username': fields.String(required=True, description='Username or email'),
    'password': fields.String(required=True, description='Password')
})

auth_response_model = auth_ns.model('AuthResponse', {
    'message': fields.String(description='Response message'),
    'access_token': fields.String(description='JWT access token'),
    'user': fields.Raw(description='User object')
})


@auth_ns.route('/register')
class Register(Resource):
    @auth_ns.expect(register_model)
    @auth_ns.marshal_with(auth_response_model, code=201)
    @auth_ns.doc(description='Register a new user')
    def post(self):
        """Register a new user"""
        data = auth_ns.payload
        response, status_code = AuthController.register(data)
        return response, status_code


@auth_ns.route('/login')
class Login(Resource):
    @auth_ns.expect(login_model)
    @auth_ns.marshal_with(auth_response_model)
    @auth_ns.doc(description='Login and get JWT token')
    def post(self):
        """Login and get JWT access token"""
        data = auth_ns.payload
        response, status_code = AuthController.login(data)
        return response, status_code
