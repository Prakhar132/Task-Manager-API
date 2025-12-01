from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_restx import Api
from flask_migrate import Migrate
from app.config import Config

# Initialize extensions
db = SQLAlchemy()
jwt = JWTManager()
migrate = Migrate()

def create_app(config_class=Config):
    """Application factory pattern"""
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Initialize extensions
    db.init_app(app)
    jwt.init_app(app)
    migrate.init_app(app, db)
    
    # Initialize API with Swagger documentation
    authorizations = {
        'Bearer Auth': {
            'type': 'apiKey',
            'in': 'header',
            'name': 'Authorization',
            'description': 'JWT Authorization header using the Bearer scheme. Example: "Authorization: Bearer {token}"'
        }
    }
    
    api = Api(
        app,
        version='1.0',
        title='Task Manager API',
        description='A RESTful API for managing tasks with user authentication',
        doc='/api/docs/',
        prefix='/api',
        authorizations=authorizations,
        security='Bearer Auth'
    )
    
    # Register blueprints/routes
    from app.routers.auth_routes import auth_ns
    from app.routers.task_routes import task_ns
    
    api.add_namespace(auth_ns, path='/auth')
    api.add_namespace(task_ns, path='/tasks')
    
    # Register error handlers
    from app.middleware.error_handler import register_error_handlers
    register_error_handlers(app)
    
    # Create tables
    with app.app_context():
        db.create_all()
    
    return app

