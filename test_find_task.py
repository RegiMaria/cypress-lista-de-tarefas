"""
Unit tests for find_task_by_id function
"""
import sys
sys.path.insert(0, '.')

from app import tasks, find_task_by_id, create_task


def test_find_existing_task():
    """Test that find_task_by_id returns the correct task when it exists"""
    # Clear tasks list
    tasks.clear()
    
    # Create some test tasks
    task1 = create_task("Task 1")
    task2 = create_task("Task 2")
    task3 = create_task("Task 3")
    
    # Test finding each task
    found1 = find_task_by_id(task1['id'])
    assert found1 is not None, "Should find task1"
    assert found1['id'] == task1['id'], "Should return correct ID"
    assert found1['title'] == "Task 1", "Should return correct title"
    
    found2 = find_task_by_id(task2['id'])
    assert found2 is not None, "Should find task2"
    assert found2['id'] == task2['id'], "Should return correct ID"
    assert found2['title'] == "Task 2", "Should return correct title"
    
    found3 = find_task_by_id(task3['id'])
    assert found3 is not None, "Should find task3"
    assert found3['id'] == task3['id'], "Should return correct ID"
    assert found3['title'] == "Task 3", "Should return correct title"
    
    print("✓ test_find_existing_task passed")


def test_find_nonexistent_task():
    """Test that find_task_by_id returns None for non-existent IDs"""
    # Clear tasks list
    tasks.clear()
    
    # Create a task
    task = create_task("Test Task")
    
    # Try to find a non-existent ID
    found = find_task_by_id("non-existent-id-12345")
    assert found is None, "Should return None for non-existent ID"
    
    # Try with a valid UUID format but not in the list
    found = find_task_by_id("550e8400-e29b-41d4-a716-446655440000")
    assert found is None, "Should return None for valid UUID not in list"
    
    print("✓ test_find_nonexistent_task passed")


def test_find_in_empty_list():
    """Test that find_task_by_id returns None when tasks list is empty"""
    # Clear tasks list
    tasks.clear()
    
    # Try to find any ID in empty list
    found = find_task_by_id("any-id")
    assert found is None, "Should return None when list is empty"
    
    print("✓ test_find_in_empty_list passed")


if __name__ == '__main__':
    test_find_existing_task()
    test_find_nonexistent_task()
    test_find_in_empty_list()
    print("\n✓ All tests passed!")
