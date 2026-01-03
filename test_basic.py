#!/usr/bin/env python3
"""Basic test to verify the todo app functionality."""

from src.services.todo_service import TodoService
from src.cli.display import TodoDisplay

def test_basic_functionality():
    print("Testing basic functionality...")

    # Create service and display instances
    service = TodoService()
    display = TodoDisplay()

    # Test adding a task
    print("\n1. Testing add_task:")
    try:
        task1 = service.add_task("Buy groceries")
        print(f"   Added task: {task1.description} (ID: {task1.id})")
        print(f"   Success message: {display.success_add(task1.description)}")
    except Exception as e:
        print(f"   Error adding task: {e}")
        return False

    # Test adding another task
    print("\n2. Testing add_task again:")
    try:
        task2 = service.add_task("Call mom")
        print(f"   Added task: {task2.description} (ID: {task2.id})")
        print(f"   Success message: {display.success_add(task2.description)}")
    except Exception as e:
        print(f"   Error adding task: {e}")
        return False

    # Test listing tasks
    print("\n3. Testing list_tasks:")
    try:
        tasks = service.list_tasks()
        print(f"   Found {len(tasks)} tasks")
        task_list_str = display.task_list(tasks)
        print(f"   Task list display:\n{task_list_str}")
    except Exception as e:
        print(f"   Error listing tasks: {e}")
        return False

    # Test updating a task
    print("\n4. Testing update_task:")
    try:
        updated_task = service.update_task(1, "Buy groceries (milk, eggs, bread)")
        print(f"   Updated task: {updated_task.description}")
        print(f"   Success message: {display.success_update(updated_task.id, updated_task.description)}")
    except Exception as e:
        print(f"   Error updating task: {e}")
        return False

    # Test marking a task as complete
    print("\n5. Testing complete_task:")
    try:
        completed_task = service.complete_task(1)
        print(f"   Completed task: {completed_task.description} (completed: {completed_task.completed})")
        print(f"   Success message: {display.success_complete(completed_task.id)}")
    except Exception as e:
        print(f"   Error completing task: {e}")
        return False

    # Test listing tasks again to see changes
    print("\n6. Testing list_tasks after updates:")
    try:
        tasks = service.list_tasks()
        print(f"   Found {len(tasks)} tasks")
        task_list_str = display.task_list(tasks)
        print(f"   Task list display:\n{task_list_str}")
    except Exception as e:
        print(f"   Error listing tasks: {e}")
        return False

    # Test deleting a task
    print("\n7. Testing delete_task:")
    try:
        service.delete_task(2)
        print(f"   Success message: {display.success_delete(2)}")

        # List tasks to confirm deletion
        tasks = service.list_tasks()
        print(f"   After deletion, found {len(tasks)} tasks")
        task_list_str = display.task_list(tasks)
        print(f"   Task list display:\n{task_list_str}")
    except Exception as e:
        print(f"   Error deleting task: {e}")
        return False

    print("\n8. Testing error handling:")
    try:
        # Try to get a non-existent task
        service.get_task(999)
        print("   ERROR: Should have failed to get non-existent task")
        return False
    except Exception as e:
        print(f"   Correctly caught error for non-existent task: {e}")

    try:
        # Try to add an empty task
        service.add_task("")
        print("   ERROR: Should have failed to add empty task")
        return False
    except Exception as e:
        print(f"   Correctly caught error for empty task: {e}")

    print("\nAll tests passed!")
    return True

if __name__ == "__main__":
    success = test_basic_functionality()
    if success:
        print("\n[SUCCESS] Basic functionality test completed successfully!")
    else:
        print("\n[ERROR] Tests failed!")
        exit(1)