"""
Unit tests for DELETE /tasks/<task_id> endpoint

Validates Requirements 4.1, 4.2, 4.4, 6.3, 6.4
"""

import pytest
import json
from app import app, tasks


@pytest.fixture
def client():
    """Create a test client for the Flask app"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


@pytest.fixture(autouse=True)
def reset_tasks():
    """Reset tasks list before each test"""
    tasks.clear()
    yield
    tasks.clear()


def test_delete_existing_task_returns_200(client):
    """Test that deleting an existing task returns 200 OK"""
    # Create a task first
    response = client.post('/tasks', 
                          data=json.dumps({'title': 'Test Task'}),
                          content_type='application/json')
    task_id = response.get_json()['id']
    
    # Delete the task
    response = client.delete(f'/tasks/{task_id}')
    
    # Assert status code
    assert response.status_code == 200
    
    # Assert response message
    data = response.get_json()
    assert 'message' in data
    assert data['message'] == 'Tarefa excluída com sucesso'


def test_delete_existing_task_removes_from_system(client):
    """Test that deleting a task removes it from the system"""
    # Create a task first
    response = client.post('/tasks', 
                          data=json.dumps({'title': 'Test Task'}),
                          content_type='application/json')
    task_id = response.get_json()['id']
    
    # Delete the task
    client.delete(f'/tasks/{task_id}')
    
    # Verify task is no longer in the list
    response = client.get('/tasks')
    tasks_list = response.get_json()
    
    assert len(tasks_list) == 0
    assert not any(task['id'] == task_id for task in tasks_list)


def test_delete_nonexistent_task_returns_404(client):
    """Test that deleting a non-existent task returns 404 Not Found"""
    # Try to delete a task that doesn't exist
    fake_id = '550e8400-e29b-41d4-a716-446655440000'
    response = client.delete(f'/tasks/{fake_id}')
    
    # Assert status code
    assert response.status_code == 404
    
    # Assert error message
    data = response.get_json()
    assert 'error' in data
    assert data['error'] == 'Tarefa não encontrada'


def test_delete_returns_json(client):
    """Test that DELETE endpoint returns JSON response"""
    # Create a task first
    response = client.post('/tasks', 
                          data=json.dumps({'title': 'Test Task'}),
                          content_type='application/json')
    task_id = response.get_json()['id']
    
    # Delete the task
    response = client.delete(f'/tasks/{task_id}')
    
    # Assert Content-Type is JSON
    assert response.content_type == 'application/json'


def test_delete_multiple_tasks_independently(client):
    """Test that deleting tasks works independently for multiple tasks"""
    # Create multiple tasks
    task1_response = client.post('/tasks', 
                                 data=json.dumps({'title': 'Task 1'}),
                                 content_type='application/json')
    task1_id = task1_response.get_json()['id']
    
    task2_response = client.post('/tasks', 
                                 data=json.dumps({'title': 'Task 2'}),
                                 content_type='application/json')
    task2_id = task2_response.get_json()['id']
    
    task3_response = client.post('/tasks', 
                                 data=json.dumps({'title': 'Task 3'}),
                                 content_type='application/json')
    task3_id = task3_response.get_json()['id']
    
    # Delete task 2
    response = client.delete(f'/tasks/{task2_id}')
    assert response.status_code == 200
    
    # Verify only task 2 was deleted
    response = client.get('/tasks')
    tasks_list = response.get_json()
    
    assert len(tasks_list) == 2
    remaining_ids = [task['id'] for task in tasks_list]
    assert task1_id in remaining_ids
    assert task2_id not in remaining_ids
    assert task3_id in remaining_ids


def test_delete_already_deleted_task_returns_404(client):
    """Test that deleting an already deleted task returns 404"""
    # Create a task
    response = client.post('/tasks', 
                          data=json.dumps({'title': 'Test Task'}),
                          content_type='application/json')
    task_id = response.get_json()['id']
    
    # Delete the task once
    response = client.delete(f'/tasks/{task_id}')
    assert response.status_code == 200
    
    # Try to delete again
    response = client.delete(f'/tasks/{task_id}')
    assert response.status_code == 404
    assert 'error' in response.get_json()


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
