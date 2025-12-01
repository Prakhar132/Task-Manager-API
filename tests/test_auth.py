import pytest
import json

def test_register_success(client):
    """Test successful user registration"""
    user_data = {
        'username': 'newuser',
        'email': 'newuser@example.com',
        'password': 'password123'
    }
    response = client.post('/api/auth/register', json=user_data)
    
    assert response.status_code == 201
    data = response.get_json()
    assert 'message' in data
    assert 'user' in data
    assert data['user']['username'] == 'newuser'
    assert data['user']['email'] == 'newuser@example.com'

def test_register_duplicate_username(client):
    """Test registration with duplicate username"""
    user_data = {
        'username': 'testuser',
        'email': 'test1@example.com',
        'password': 'password123'
    }
    # First registration
    client.post('/api/auth/register', json=user_data)
    
    # Second registration with same username
    response = client.post('/api/auth/register', json=user_data)
    assert response.status_code == 400
    data = response.get_json()
    assert 'Username already exists' in data['message']

def test_register_duplicate_email(client):
    """Test registration with duplicate email"""
    user_data1 = {
        'username': 'user1',
        'email': 'same@example.com',
        'password': 'password123'
    }
    user_data2 = {
        'username': 'user2',
        'email': 'same@example.com',
        'password': 'password123'
    }
    # First registration
    client.post('/api/auth/register', json=user_data1)
    
    # Second registration with same email
    response = client.post('/api/auth/register', json=user_data2)
    assert response.status_code == 400
    data = response.get_json()
    assert 'Email already exists' in data['message']

def test_register_invalid_email(client):
    """Test registration with invalid email"""
    user_data = {
        'username': 'testuser',
        'email': 'invalid-email',
        'password': 'password123'
    }
    response = client.post('/api/auth/register', json=user_data)
    assert response.status_code == 400
    data = response.get_json()
    assert 'Invalid email format' in data['message']

def test_register_short_password(client):
    """Test registration with short password"""
    user_data = {
        'username': 'testuser',
        'email': 'test@example.com',
        'password': '12345'
    }
    response = client.post('/api/auth/register', json=user_data)
    assert response.status_code == 400
    data = response.get_json()
    assert 'Password must be at least 6 characters' in data['message']

def test_login_success(client):
    """Test successful login"""
    # First register a user
    user_data = {
        'username': 'loginuser',
        'email': 'login@example.com',
        'password': 'password123'
    }
    client.post('/api/auth/register', json=user_data)
    
    # Then login
    login_data = {
        'username': 'loginuser',
        'password': 'password123'
    }
    response = client.post('/api/auth/login', json=login_data)
    
    assert response.status_code == 200
    data = response.get_json()
    assert 'access_token' in data
    assert 'user' in data
    assert data['user']['username'] == 'loginuser'

def test_login_with_email(client):
    """Test login with email instead of username"""
    # First register a user
    user_data = {
        'username': 'emailuser',
        'email': 'email@example.com',
        'password': 'password123'
    }
    client.post('/api/auth/register', json=user_data)
    
    # Login with email
    login_data = {
        'username': 'email@example.com',
        'password': 'password123'
    }
    response = client.post('/api/auth/login', json=login_data)
    
    assert response.status_code == 200
    data = response.get_json()
    assert 'access_token' in data

def test_login_invalid_credentials(client):
    """Test login with invalid credentials"""
    login_data = {
        'username': 'nonexistent',
        'password': 'wrongpass'
    }
    response = client.post('/api/auth/login', json=login_data)
    
    assert response.status_code == 401
    data = response.get_json()
    assert 'Invalid username or password' in data['message']

def test_login_wrong_password(client):
    """Test login with wrong password"""
    # First register a user
    user_data = {
        'username': 'wrongpassuser',
        'email': 'wrongpass@example.com',
        'password': 'correctpass'
    }
    client.post('/api/auth/register', json=user_data)
    
    # Try to login with wrong password
    login_data = {
        'username': 'wrongpassuser',
        'password': 'wrongpass'
    }
    response = client.post('/api/auth/login', json=login_data)
    
    assert response.status_code == 401
    data = response.get_json()
    assert 'Invalid username or password' in data['message']

