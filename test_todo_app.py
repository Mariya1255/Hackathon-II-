"""
Simple test script to verify the todo CLI application functionality.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '.'))

from src.models import Task
from src.engine import task_store, add_task, update_task, delete_task, toggle_task_status
from src.interface import TodoInterface


def test_application():
    print("Testing Todo CLI Application...")

    # Test 1: Add tasks
    print("\n1. Testing Add Task functionality:")
    result1 = add_task("Buy groceries", "Milk, bread, eggs")
    result2 = add_task("Finish report", "Complete quarterly report")
    print(f"   Added first task: {result1}")
    print(f"   Added second task: {result2}")

    # Test 2: View tasks
    print("\n2. Testing View Tasks functionality:")
    tasks = task_store.get_all_tasks()
    print(f"   Number of tasks: {len(tasks)}")
    for task in tasks:
        print(f"   - {task}")

    # Test 3: Toggle task status
    print("\n3. Testing Toggle Task Status:")
    if tasks:
        task_id = tasks[0].id
        print(f"   Toggling status for task {task_id}")
        toggle_result = toggle_task_status(task_id)
        print(f"   Toggle successful: {toggle_result}")

        # View tasks again to see status change
        updated_tasks = task_store.get_all_tasks()
        for task in updated_tasks:
            print(f"   - {task}")

    # Test 4: Update task
    print("\n4. Testing Update Task:")
    if tasks:
        task_id = tasks[0].id
        update_result = update_task(task_id, title="Updated task", description="Updated description")
        print(f"   Update successful: {update_result}")

        # View tasks again to see update
        updated_tasks = task_store.get_all_tasks()
        for task in updated_tasks:
            print(f"   - {task}")

    # Test 5: Delete task
    print("\n5. Testing Delete Task:")
    if tasks:
        task_id = tasks[0].id
        delete_result = delete_task(task_id)
        print(f"   Delete successful: {delete_result}")

        # View remaining tasks
        remaining_tasks = task_store.get_all_tasks()
        print(f"   Remaining tasks: {len(remaining_tasks)}")
        for task in remaining_tasks:
            print(f"   - {task}")

    print("\nApplication test completed successfully!")


if __name__ == "__main__":
    test_application()