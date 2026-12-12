"""
Unit test for create_task function
"""
import sys
import uuid as uuid_module

# Import the function to test
from app import create_task, tasks

def test_create_task_generates_uuid():
    """Test that create_task generates a valid UUID v4"""
    # Clear tasks list
    tasks.clear()
    
    # Create a task
    title = "Test task"
    task = create_task(title)
    
    # Check that the task has an id field
    assert 'id' in task, "Task should have an 'id' field"
    
    # Check that the id is a valid UUID string
    try:
        uuid_obj = uuid_module.UUID(task['id'], version=4)
        print(f"✓ Generated valid UUID v4: {task['id']}")
    except ValueError:
        raise AssertionError(f"Task id '{task['id']}' is not a valid UUID v4")
    
    # Check that the task has the correct title
    assert task['title'] == title, f"Task title should be '{title}', got '{task['title']}'"
    print(f"✓ Task has correct title: {task['title']}")

def test_create_task_adds_to_list():
    """Test that create_task adds the task to the global tasks list"""
    # Clear tasks list
    tasks.clear()
    
    # Create a task
    title = "Another test task"
    task = create_task(title)
    
    # Check that the task was added to the list
    assert len(tasks) == 1, f"Tasks list should have 1 task, has {len(tasks)}"
    print(f"✓ Task added to global list (length: {len(tasks)})")
    
    # Check that the task in the list is the same as the returned task
    assert tasks[0] == task, "Task in list should be the same as returned task"
    print(f"✓ Task in list matches returned task")

def test_create_task_generates_unique_ids():
    """Test that multiple tasks get unique IDs"""
    # Clear tasks list
    tasks.clear()
    
    # Create multiple tasks
    task1 = create_task("Task 1")
    task2 = create_task("Task 2")
    task3 = create_task("Task 3")
    
    # Check that all IDs are different
    ids = [task1['id'], task2['id'], task3['id']]
    unique_ids = set(ids)
    
    assert len(unique_ids) == 3, f"All IDs should be unique, got {len(unique_ids)} unique out of 3"
    print(f"✓ All {len(ids)} tasks have unique IDs")

def test_create_task_preserves_title():
    """Test that create_task preserves the exact title provided"""
    # Clear tasks list
    tasks.clear()
    
    # Test with various titles
    test_titles = [
        "Simple task",
        "Task with números 123",
        "Task with special chars !@#$%",
        "   Task with spaces   ",
        "Task\nwith\nnewlines",
    ]
    
    for title in test_titles:
        task = create_task(title)
        assert task['title'] == title, f"Title should be preserved exactly, expected '{title}', got '{task['title']}'"
    
    print(f"✓ All {len(test_titles)} different title formats preserved correctly")

if __name__ == "__main__":
    print("Running tests for create_task function...\n")
    
    try:
        test_create_task_generates_uuid()
        print()
        test_create_task_adds_to_list()
        print()
        test_create_task_generates_unique_ids()
        print()
        test_create_task_preserves_title()
        print()
        print("=" * 50)
        print("All tests passed! ✓")
        print("=" * 50)
    except AssertionError as e:
        print(f"\n✗ Test failed: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        sys.exit(1)
