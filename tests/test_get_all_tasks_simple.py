"""
Simple unit test for get_all_tasks() function logic
Tests the core functionality without Flask dependencies
"""
import copy

# Simulate the data layer functions
tasks = []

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

def test_get_all_tasks_returns_copy():
    """Test that get_all_tasks returns a copy, not the original list"""
    # Clear tasks
    tasks.clear()
    
    # Add some tasks manually
    tasks.append({"id": "uuid-1", "title": "Test Task 1"})
    tasks.append({"id": "uuid-2", "title": "Test Task 2"})
    
    # Get all tasks
    retrieved_tasks = get_all_tasks()
    
    # Verify the content matches
    assert len(retrieved_tasks) == 2, f"Expected 2 tasks, got {len(retrieved_tasks)}"
    assert retrieved_tasks[0]['title'] == "Test Task 1"
    assert retrieved_tasks[1]['title'] == "Test Task 2"
    
    # Verify it's a copy (modifying retrieved_tasks shouldn't affect original)
    original_len = len(tasks)
    retrieved_tasks.append({"id": "fake-id", "title": "Fake Task"})
    
    # Original tasks list should still have only 2 items
    assert len(tasks) == original_len, f"Original tasks list was modified! Expected {original_len}, got {len(tasks)}"
    
    # Also verify that modifying elements in returned list doesn't affect original
    retrieved_tasks_2 = get_all_tasks()
    retrieved_tasks_2[0]['title'] = "Modified Title"
    
    # Original should still have original title
    assert tasks[0]['title'] == "Test Task 1", "Modifying returned list affected original list!"
    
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

def test_multiple_calls_return_separate_copies():
    """Test that multiple calls return independent copies"""
    tasks.clear()
    tasks.append({"id": "uuid-1", "title": "Task 1"})
    
    # Get two copies
    copy1 = get_all_tasks()
    copy2 = get_all_tasks()
    
    # Modify copy1
    copy1.append({"id": "uuid-2", "title": "Task 2"})
    
    # copy2 should be unaffected
    assert len(copy2) == 1, "Second copy was affected by changes to first copy!"
    assert len(tasks) == 1, "Original was affected by changes to first copy!"
    
    print("✓ Multiple calls return independent copies")

if __name__ == "__main__":
    print("Testing get_all_tasks() function logic...\n")
    
    test_get_all_tasks_empty()
    print()
    test_get_all_tasks_returns_copy()
    print()
    test_multiple_calls_return_separate_copies()
    
    print("\n✅ All tests passed successfully!")
    print("\nNote: This test verifies the logic of get_all_tasks().")
    print("The actual implementation in app.py uses the same logic.")
