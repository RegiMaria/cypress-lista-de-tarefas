"""
Gerenciador de Tarefas - Backend API
Educational project demonstrating Flask REST API with CORS support
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
import uuid
import copy

# Initialize Flask application
app = Flask(__name__, static_folder='static')

# Configure CORS to allow frontend requests
# In production, replace '*' with specific frontend origin
CORS(app, resources={r"/*": {"origins": "*"}})

# In-memory data storage
# Tasks are stored as dictionaries with 'id' and 'title' fields
tasks = []


def create_task(title: str) -> dict:
    """
    Create a new task with a unique UUID identifier.
    
    Args:
        title: The task title provided by the user
        
    Returns:
        A dictionary containing the task with 'id' and 'title' fields
    """
    task = {
        'id': str(uuid.uuid4()),
        'title': title
    }
    tasks.append(task)
    return task


def get_all_tasks() -> list:
    """
    Retrieve all tasks from the system.
    
    Returns a deep copy of the tasks list to prevent accidental modifications
    to the original data structure or the task objects within it.
    
    Returns:
        list: A deep copy of the tasks list containing all task dictionaries
        
    Validates: Requirement 3.2
    """
    return copy.deepcopy(tasks)


def delete_task(task_id: str) -> bool:
    """
    Remove a task from the system by its ID.
    
    Args:
        task_id: The unique identifier of the task to delete
        
    Returns:
        True if the task was found and removed, False if not found
    """
    for i, task in enumerate(tasks):
        if task['id'] == task_id:
            tasks.pop(i)
            return True
    return False


def find_task_by_id(task_id: str) -> dict | None:
    """
    Search for a task by its unique identifier.
    
    Args:
        task_id: The UUID string of the task to find
        
    Returns:
        The task dictionary if found, None otherwise
    """
    for task in tasks:
        if task['id'] == task_id:
            return task
    return None


@app.route('/tasks', methods=['POST'])
def create_task_endpoint():
    """
    Create a new task via POST request.
    
    Expects JSON body with 'title' field.
    Returns 201 Created with the new task object.
    
    Validates: Requirements 1.1, 1.2, 6.1, 6.4
    """
    data = request.get_json()
    title = data.get('title', '')
    
    # Create the task
    task = create_task(title)
    
    return jsonify(task), 201


@app.route('/tasks/<task_id>', methods=['DELETE'])
def delete_task_endpoint(task_id):
    """
    Delete a task via DELETE request.
    
    Expects task_id in the URL path.
    Returns 200 OK with success message if task was deleted.
    Returns 404 Not Found if task doesn't exist.
    
    Validates: Requirements 4.1, 4.2, 4.4, 6.3, 6.4
    """
    # Try to delete the task
    success = delete_task(task_id)
    
    if success:
        return jsonify({'message': 'Tarefa excluída com sucesso'}), 200
    else:
        return jsonify({'error': 'Tarefa não encontrada'}), 404


@app.route('/tasks', methods=['GET'])
def get_tasks_endpoint():
    """
    List all tasks via GET request.
    
    Returns all tasks in the system or an empty array if none exist.
    Returns 200 OK with JSON array of tasks.
    
    Validates: Requirements 3.1, 3.2, 3.4, 6.2, 6.4
    """
    tasks_list = get_all_tasks()
    return jsonify(tasks_list), 200


@app.route('/')
def index():
    """Serve the main HTML page"""
    return app.send_static_file('index.html')


if __name__ == '__main__':
    # Run development server
    # Debug mode enables auto-reload and detailed error messages
    app.run(debug=True, host='0.0.0.0', port=5000)
