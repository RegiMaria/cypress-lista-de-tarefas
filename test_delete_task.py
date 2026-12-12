"""
Simple test to verify delete_task function works correctly
"""
import sys
sys.path.insert(0, '.')

from app import tasks, create_task, delete_task


def test_delete_existing_task():
    """Test deleting a task that exists"""
    # Clear tasks list
    tasks.clear()
    
    # Create a task
    task = create_task("Test Task 1")
    task_id = task['id']
    
    # Verify task was added
    assert len(tasks) == 1
    assert tasks[0]['id'] == task_id
    
    # Delete the task
    result = delete_task(task_id)
    
    # Verify deletion was successful
    assert result == True
    assert len(tasks) == 0
    print("✓ Test passed: delete_existing_task")


def test_delete_nonexistent_task():
    """Test deleting a task that doesn't exist"""
    # Clear tasks list
    tasks.clear()
    
    # Try to delete a non-existent task
    result = delete_task("nonexistent-id-12345")
    
    # Verify deletion failed
    assert result == False
    assert len(tasks) == 0
    print("✓ Test passed: delete_nonexistent_task")


def test_delete_specific_task_from_multiple():
    """Test deleting a specific task when multiple exist"""
    # Clear tasks list
    tasks.clear()
    
    # Create multiple tasks
    task1 = create_task("Task 1")
    task2 = create_task("Task 2")
    task3 = create_task("Task 3")
    
    # Verify all tasks were added
    assert len(tasks) == 3
    
    # Delete the middle task
    result = delete_task(task2['id'])
    
    # Verify deletion was successful
    assert result == True
    assert len(tasks) == 2
    assert tasks[0]['id'] == task1['id']
    assert tasks[1]['id'] == task3['id']
    print("✓ Test passed: delete_specific_task_from_multiple")


if __name__ == '__main__':
    test_delete_existing_task()
    test_delete_nonexistent_task()
    test_delete_specific_task_from_multiple()
    print("\n✓ All tests passed!")
