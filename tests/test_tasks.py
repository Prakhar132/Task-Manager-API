import pytest
import json

def test_create_task_success(client, auth_headers):
    """Test successful task creation"""
    task_data = {
        'title': 'New Task',
        'description': 'Task description',
        'completed': False
    }
    response = client.post('/api/tasks', json=task_data, headers=auth_headers)
    
    assert response.status_code == 201
    data = response.get_json()
    assert 'task' in data
    assert data['task']['title'] == 'New Task'
    assert data['task']['description'] == 'Task description'
    assert data['task']['completed'] == False

def test_create_task_without_auth(client):
    """Test task creation without authentication"""
    task_data = {
        'title': 'New Task',
        'description': 'Task description'
    }
    response = client.post('/api/tasks', json=task_data)
    
    assert response.status_code == 401

def test_create_task_empty_title(client, auth_headers):
    """Test task creation with empty title"""
    task_data = {
        'title': '',
        'description': 'Task description'
    }
    response = client.post('/api/tasks', json=task_data, headers=auth_headers)
    
    assert response.status_code == 400

def test_get_all_tasks(client, auth_headers):
    """Test getting all tasks"""
    # Create some tasks
    for i in range(3):
        task_data = {
            'title': f'Task {i+1}',
            'description': f'Description {i+1}'
        }
        client.post('/api/tasks', json=task_data, headers=auth_headers)
    
    response = client.get('/api/tasks', headers=auth_headers)
    
    assert response.status_code == 200
    data = response.get_json()
    assert 'tasks' in data
    assert 'pagination' in data
    assert len(data['tasks']) == 3

def test_get_all_tasks_without_auth(client):
    """Test getting tasks without authentication"""
    response = client.get('/api/tasks')
    
    assert response.status_code == 401

def test_get_all_tasks_pagination(client, auth_headers):
    """Test pagination for getting all tasks"""
    # Create 15 tasks
    for i in range(15):
        task_data = {
            'title': f'Task {i+1}',
            'description': f'Description {i+1}'
        }
        client.post('/api/tasks', json=task_data, headers=auth_headers)
    
    # Get first page
    response = client.get('/api/tasks?page=1&per_page=10', headers=auth_headers)
    assert response.status_code == 200
    data = response.get_json()
    assert len(data['tasks']) == 10
    assert data['pagination']['page'] == 1
    assert data['pagination']['per_page'] == 10
    assert data['pagination']['total'] == 15
    assert data['pagination']['has_next'] == True
    
    # Get second page
    response = client.get('/api/tasks?page=2&per_page=10', headers=auth_headers)
    assert response.status_code == 200
    data = response.get_json()
    assert len(data['tasks']) == 5
    assert data['pagination']['has_next'] == False

def test_get_all_tasks_filter_completed(client, auth_headers):
    """Test filtering tasks by completed status"""
    # Create completed and incomplete tasks
    task1 = {'title': 'Completed Task', 'completed': True}
    task2 = {'title': 'Incomplete Task', 'completed': False}
    task3 = {'title': 'Another Incomplete', 'completed': False}
    
    client.post('/api/tasks', json=task1, headers=auth_headers)
    client.post('/api/tasks', json=task2, headers=auth_headers)
    client.post('/api/tasks', json=task3, headers=auth_headers)
    
    # Get only completed tasks
    response = client.get('/api/tasks?completed=true', headers=auth_headers)
    assert response.status_code == 200
    data = response.get_json()
    assert len(data['tasks']) == 1
    assert data['tasks'][0]['completed'] == True
    
    # Get only incomplete tasks
    response = client.get('/api/tasks?completed=false', headers=auth_headers)
    assert response.status_code == 200
    data = response.get_json()
    assert len(data['tasks']) == 2
    assert all(task['completed'] == False for task in data['tasks'])

def test_get_task_by_id(client, auth_headers):
    """Test getting a specific task by ID"""
    # Create a task
    task_data = {
        'title': 'Specific Task',
        'description': 'Specific description'
    }
    create_response = client.post('/api/tasks', json=task_data, headers=auth_headers)
    task_id = create_response.get_json()['task']['id']
    
    # Get the task
    response = client.get(f'/api/tasks/{task_id}', headers=auth_headers)
    
    assert response.status_code == 200
    data = response.get_json()
    assert 'task' in data
    assert data['task']['id'] == task_id
    assert data['task']['title'] == 'Specific Task'

def test_get_task_not_found(client, auth_headers):
    """Test getting a non-existent task"""
    response = client.get('/api/tasks/99999', headers=auth_headers)
    
    assert response.status_code == 404
    data = response.get_json()
    assert 'not found' in data['message'].lower()

def test_update_task_success(client, auth_headers):
    """Test successful task update"""
    # Create a task
    task_data = {
        'title': 'Original Title',
        'description': 'Original description'
    }
    create_response = client.post('/api/tasks', json=task_data, headers=auth_headers)
    task_id = create_response.get_json()['task']['id']
    
    # Update the task
    update_data = {
        'title': 'Updated Title',
        'description': 'Updated description',
        'completed': True
    }
    response = client.put(f'/api/tasks/{task_id}', json=update_data, headers=auth_headers)
    
    assert response.status_code == 200
    data = response.get_json()
    assert data['task']['title'] == 'Updated Title'
    assert data['task']['description'] == 'Updated description'
    assert data['task']['completed'] == True

def test_update_task_partial(client, auth_headers):
    """Test partial task update"""
    # Create a task
    task_data = {
        'title': 'Original Title',
        'description': 'Original description',
        'completed': False
    }
    create_response = client.post('/api/tasks', json=task_data, headers=auth_headers)
    task_id = create_response.get_json()['task']['id']
    
    # Update only title
    update_data = {'title': 'Only Title Updated'}
    response = client.put(f'/api/tasks/{task_id}', json=update_data, headers=auth_headers)
    
    assert response.status_code == 200
    data = response.get_json()
    assert data['task']['title'] == 'Only Title Updated'
    # Other fields should remain unchanged
    assert data['task']['description'] == 'Original description'

def test_update_task_not_found(client, auth_headers):
    """Test updating a non-existent task"""
    update_data = {'title': 'Updated Title'}
    response = client.put('/api/tasks/99999', json=update_data, headers=auth_headers)
    
    assert response.status_code == 404

def test_delete_task_success(client, auth_headers):
    """Test successful task deletion"""
    # Create a task
    task_data = {
        'title': 'Task to Delete',
        'description': 'This will be deleted'
    }
    create_response = client.post('/api/tasks', json=task_data, headers=auth_headers)
    task_id = create_response.get_json()['task']['id']
    
    # Delete the task
    response = client.delete(f'/api/tasks/{task_id}', headers=auth_headers)
    
    assert response.status_code == 200
    data = response.get_json()
    assert 'deleted successfully' in data['message'].lower()
    
    # Verify task is deleted
    get_response = client.get(f'/api/tasks/{task_id}', headers=auth_headers)
    assert get_response.status_code == 404

def test_delete_task_not_found(client, auth_headers):
    """Test deleting a non-existent task"""
    response = client.delete('/api/tasks/99999', headers=auth_headers)
    
    assert response.status_code == 404

def test_user_cannot_access_other_user_tasks(client, auth_headers):
    """Test that users cannot access tasks of other users"""
    # Create a task with first user
    task_data = {'title': 'User 1 Task'}
    create_response = client.post('/api/tasks', json=task_data, headers=auth_headers)
    task_id = create_response.get_json()['task']['id']
    
    # Create second user and get their token
    user2_data = {
        'username': 'user2',
        'email': 'user2@example.com',
        'password': 'password123'
    }
    client.post('/api/auth/register', json=user2_data)
    login_response = client.post('/api/auth/login', json={
        'username': 'user2',
        'password': 'password123'
    })
    user2_token = login_response.get_json()['access_token']
    user2_headers = {'Authorization': f'Bearer {user2_token}'}
    
    # Try to access first user's task
    response = client.get(f'/api/tasks/{task_id}', headers=user2_headers)
    assert response.status_code == 403
    
    # Try to update first user's task
    response = client.put(f'/api/tasks/{task_id}', json={'title': 'Hacked'}, headers=user2_headers)
    assert response.status_code == 403
    
    # Try to delete first user's task
    response = client.delete(f'/api/tasks/{task_id}', headers=user2_headers)
    assert response.status_code == 403

