import pytest
from app import create_app, db
from app.config import TestConfig
from app.models.user import User
from app.models.task import Task

@pytest.fixture
def app():
    """Create application for testing"""
    app = create_app(TestConfig)
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()

@pytest.fixture
def client(app):
    """Create test client"""
    return app.test_client()

@pytest.fixture
def auth_headers(client):
    """Create authenticated user and return auth headers"""
    # Register a test user
    user_data = {
        'username': 'testuser',
        'email': 'test@example.com',
        'password': 'testpass123'
    }
    client.post('/api/auth/register', json=user_data)
    
    # Login to get token
    response = client.post('/api/auth/login', json={
        'username': 'testuser',
        'password': 'testpass123'
    })
    token = response.get_json()['access_token']
    
    return {'Authorization': f'Bearer {token}'}

@pytest.fixture
def sample_user(app):
    """Create a sample user in the database"""
    with app.app_context():
        user = User(username='testuser', email='test@example.com')
        user.set_password('testpass123')
        db.session.add(user)
        db.session.commit()
        return user

@pytest.fixture
def sample_task(app, sample_user):
    """Create a sample task in the database"""
    with app.app_context():
        task = Task(
            title='Test Task',
            description='Test Description',
            completed=False,
            user_id=sample_user.id
        )
        db.session.add(task)
        db.session.commit()
        return task

