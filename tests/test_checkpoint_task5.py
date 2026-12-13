#!/usr/bin/env python
"""
Checkpoint Task 5: Backend API Functional Test
Tests all three endpoints (POST, GET, DELETE) to verify the backend is working correctly.
"""
import requests
import json
import uuid
import sys

BASE_URL = "http://localhost:5000"

def print_header(text):
    """Print a formatted header"""
    print("\n" + "=" * 70)
    print(f"  {text}")
    print("=" * 70)

def print_success(text):
    """Print success message"""
    print(f"  ✓ {text}")

def print_error(text):
    """Print error message"""
    print(f"  ✗ {text}")

def test_post_create_task():
    """Test POST /tasks - Create a new task"""
    print_header("TEST 1: POST /tasks - Create Task")
    
    url = f"{BASE_URL}/tasks"
    headers = {"Content-Type": "application/json"}
    data = {"title": "Test Task from Checkpoint"}
    
    try:
        response = requests.post(url, json=data, headers=headers)
        
        # Check status code
        if response.status_code != 201:
            print_error(f"Expected status 201, got {response.status_code}")
            return None
        print_success(f"Status code is 201 Created")
        
        # Parse JSON response
        task = response.json()
        print_success(f"Response is valid JSON: {json.dumps(task, indent=2)}")
        
        # Check required fields
        if 'id' not in task:
            print_error("Field 'id' is missing")
            return None
        print_success(f"Field 'id' present: {task['id']}")
        
        if 'title' not in task:
            print_error("Field 'title' is missing")
            return None
        print_success(f"Field 'title' present: {task['title']}")
        
        # Verify title matches
        if task['title'] != data['title']:
            print_error(f"Title mismatch. Sent: '{data['title']}', Received: '{task['title']}'")
            return None
        print_success("Title matches the sent data")
        
        # Verify UUID format
        try:
            uuid_obj = uuid.UUID(task['id'])
            print_success(f"ID is a valid UUID v{uuid_obj.version}")
        except ValueError:
            print_error(f"ID is not a valid UUID: {task['id']}")
            return None
        
        print_success("POST /tasks works correctly!")
        return task
        
    except requests.exceptions.ConnectionError:
        print_error("Cannot connect to server. Is Flask running on http://localhost:5000?")
        return None
    except Exception as e:
        print_error(f"Unexpected error: {str(e)}")
        return None

def test_get_list_tasks():
    """Test GET /tasks - List all tasks"""
    print_header("TEST 2: GET /tasks - List Tasks")
    
    url = f"{BASE_URL}/tasks"
    
    try:
        response = requests.get(url)
        
        # Check status code
        if response.status_code != 200:
            print_error(f"Expected status 200, got {response.status_code}")
            return None
        print_success(f"Status code is 200 OK")
        
        # Parse JSON response
        tasks = response.json()
        
        # Check it's a list
        if not isinstance(tasks, list):
            print_error(f"Expected list, got {type(tasks)}")
            return None
        print_success(f"Response is a list")
        
        # Display tasks
        print_success(f"Found {len(tasks)} task(s):")
        for i, task in enumerate(tasks, 1):
            print(f"      {i}. ID: {task.get('id', 'N/A')}, Title: {task.get('title', 'N/A')}")
        
        # Verify each task has required fields
        for task in tasks:
            if 'id' not in task or 'title' not in task:
                print_error(f"Task missing required fields: {task}")
                return None
        print_success("All tasks have required fields (id, title)")
        
        print_success("GET /tasks works correctly!")
        return tasks
        
    except requests.exceptions.ConnectionError:
        print_error("Cannot connect to server. Is Flask running on http://localhost:5000?")
        return None
    except Exception as e:
        print_error(f"Unexpected error: {str(e)}")
        return None

def test_delete_task(task_id):
    """Test DELETE /tasks/{id} - Delete a task"""
    print_header(f"TEST 3: DELETE /tasks/{task_id} - Delete Task")
    
    url = f"{BASE_URL}/tasks/{task_id}"
    
    try:
        response = requests.delete(url)
        
        # Check status code (200 or 204 are acceptable)
        if response.status_code not in [200, 204]:
            print_error(f"Expected status 200 or 204, got {response.status_code}")
            return False
        print_success(f"Status code is {response.status_code}")
        
        # If 200, check for success message
        if response.status_code == 200:
            result = response.json()
            if 'message' in result:
                print_success(f"Success message: {result['message']}")
        
        # Verify task is actually deleted by trying to GET all tasks
        print("\n  Verifying task was deleted...")
        get_response = requests.get(f"{BASE_URL}/tasks")
        if get_response.status_code == 200:
            tasks = get_response.json()
            task_ids = [task['id'] for task in tasks]
            if task_id in task_ids:
                print_error(f"Task {task_id} still exists after deletion!")
                return False
            print_success(f"Task {task_id} no longer appears in the task list")
        
        print_success("DELETE /tasks/{id} works correctly!")
        return True
        
    except requests.exceptions.ConnectionError:
        print_error("Cannot connect to server. Is Flask running on http://localhost:5000?")
        return False
    except Exception as e:
        print_error(f"Unexpected error: {str(e)}")
        return False

def test_delete_nonexistent_task():
    """Test DELETE with a non-existent task ID (should return 404)"""
    print_header("TEST 4: DELETE non-existent task - Should return 404")
    
    # Generate a random UUID that doesn't exist
    nonexistent_id = str(uuid.uuid4())
    url = f"{BASE_URL}/tasks/{nonexistent_id}"
    
    try:
        response = requests.delete(url)
        
        # Check status code should be 404
        if response.status_code != 404:
            print_error(f"Expected status 404, got {response.status_code}")
            return False
        print_success(f"Status code is 404 Not Found")
        
        # Check for error message
        result = response.json()
        if 'error' in result:
            print_success(f"Error message: {result['error']}")
        
        print_success("DELETE returns 404 for non-existent tasks correctly!")
        return True
        
    except Exception as e:
        print_error(f"Unexpected error: {str(e)}")
        return False

def test_uuid_uniqueness():
    """Test that multiple created tasks have unique UUIDs"""
    print_header("TEST 5: UUID Uniqueness - Create multiple tasks")
    
    url = f"{BASE_URL}/tasks"
    headers = {"Content-Type": "application/json"}
    created_ids = []
    
    try:
        # Create 5 tasks
        for i in range(5):
            data = {"title": f"Uniqueness Test Task {i+1}"}
            response = requests.post(url, json=data, headers=headers)
            
            if response.status_code != 201:
                print_error(f"Failed to create task {i+1}")
                return False
            
            task = response.json()
            created_ids.append(task['id'])
            print(f"  Created task {i+1} with ID: {task['id']}")
        
        # Check uniqueness
        if len(created_ids) != len(set(created_ids)):
            print_error("Duplicate IDs found!")
            return False
        print_success(f"All {len(created_ids)} task IDs are unique")
        
        # Clean up - delete the created tasks
        print("\n  Cleaning up created tasks...")
        for task_id in created_ids:
            requests.delete(f"{BASE_URL}/tasks/{task_id}")
        print_success("Test tasks cleaned up")
        
        return True
        
    except Exception as e:
        print_error(f"Unexpected error: {str(e)}")
        return False

def main():
    """Run all checkpoint tests"""
    print("\n" + "=" * 70)
    print("  TASK 5 CHECKPOINT: Backend API Functional Test")
    print("  Testing POST /tasks, GET /tasks, DELETE /tasks/{id}")
    print("=" * 70)
    
    all_passed = True
    
    # Test 1: POST - Create a task
    created_task = test_post_create_task()
    if created_task is None:
        all_passed = False
        print("\n⚠️  Cannot continue tests without a created task. Stopping.")
        return False
    
    # Test 2: GET - List tasks
    tasks = test_get_list_tasks()
    if tasks is None:
        all_passed = False
    
    # Test 3: DELETE - Delete the created task
    if created_task:
        success = test_delete_task(created_task['id'])
        if not success:
            all_passed = False
    
    # Test 4: DELETE non-existent task (should return 404)
    success = test_delete_nonexistent_task()
    if not success:
        all_passed = False
    
    # Test 5: UUID uniqueness
    success = test_uuid_uniqueness()
    if not success:
        all_passed = False
    
    # Final summary
    print("\n" + "=" * 70)
    if all_passed:
        print("  ✓✓✓ ALL TESTS PASSED! ✓✓✓")
        print("  Task 5 Checkpoint Complete: Backend API is fully functional")
        print("=" * 70)
        print("\n  Summary:")
        print("    • POST /tasks creates tasks with unique UUIDs ✓")
        print("    • GET /tasks lists all tasks ✓")
        print("    • DELETE /tasks/{id} removes existing tasks ✓")
        print("    • DELETE returns 404 for non-existent tasks ✓")
        print("    • All generated IDs are valid UUIDs ✓")
        print("\n  You can proceed to Task 6 (Frontend implementation)")
        return True
    else:
        print("  ✗✗✗ SOME TESTS FAILED ✗✗✗")
        print("  Please fix the issues before proceeding")
        print("=" * 70)
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
