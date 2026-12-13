"""
Unit test for get_all_tasks() function
Tests that the function returns a copy of the tasks list
"""

import sys
sys.path.insert(0, '.')

from app import get_all_tasks, tasks, create_task

def test_get_all_tasks_returns_copy():
    """Test that get_all_tasks returns a copy, not the original list"""
    # Clear tasks
    tasks.clear()
    
    # Create some tasks
    task1 = create_task("Test Task 1")
    task2 = create_task("Test Task 2")
    
    # Get all tasks
    retrieved_tasks = get_all_tasks()
    
    # Verify the content matches
    assert len(retrieved_tasks) == 2, f"Expected 2 tasks, got {len(retrieved_tasks)}"
    assert retrieved_tasks[0]['title'] == "Test Task 1"
    assert retrieved_tasks[1]['title'] == "Test Task 2"
    
    # Verify it's a copy (modifying retrieved_tasks shouldn't affect original)
    retrieved_tasks.append({"id": "fake-id", "title": "Fake Task"})
    
    # Original tasks list should still have only 2 items
    assert len(tasks) == 2, f"Original tasks list was modified! Expected 2, got {len(tasks)}"
    
    print("✓ get_all_tasks() returns a proper copy of the tasks list")
    print("✓ Modifying returned list doesn't affect original")
    print("✓ All tests passed!")

def test_get_all_tasks_empty():
    """Test that get_all_tasks returns empty list when no tasks exist"""
    tasks.clear()
    
    retrieved_tasks = get_all_tasks()
    
    assert len(retrieved_tasks) == 0, f"Expected empty list, got {len(retrieved_tasks)} items"
    assert isinstance(retrieved_tasks, list), "Should return a list"
    
    print("✓ get_all_tasks() returns empty list when no tasks exist")

if __name__ == "__main__":
    print("Testing get_all_tasks() function...\n")
    
    test_get_all_tasks_empty()
    print()
    test_get_all_tasks_returns_copy()
    
    print("\n✅ All tests passed successfully!")
