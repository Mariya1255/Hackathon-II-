#!/usr/bin/env python3
"""
Demo script to showcase the functionality of the todo CLI application.
This script demonstrates all the main features without requiring user input.
"""

from src.engine import task_store, add_task, update_task, toggle_task_status, delete_task
from src.models import Task

def demo_add_task():
    """Demonstrate adding tasks"""
    print("=== ADDING TASKS ===")
    add_task("Complete project proposal", "Finish writing the project proposal document")
    add_task("Buy groceries", "Milk, eggs, bread, fruits")
    add_task("Schedule meeting", "Team sync for upcoming sprint")
    print("Added 3 tasks to the todo list\n")

def demo_view_tasks():
    """Demonstrate viewing tasks"""
    print("=== VIEWING ALL TASKS ===")
    tasks = task_store.get_all_tasks()

    if not tasks:
        print("No tasks found.\n")
        return

    print(f"Total tasks: {len(tasks)}")
    for task in tasks:
        status_symbol = "[X]" if task.is_completed else "[ ]"
        print(f"{status_symbol} {task.id}. {task.title}")
        if task.description:
            print(f"   Description: {task.description}")
        print()

def demo_update_task():
    """Demonstrate updating a task"""
    print("=== UPDATING A TASK ===")
    tasks = task_store.get_all_tasks()
    if tasks:
        task_id = tasks[0].id
        original_title = tasks[0].title
        update_task(task_id, title=f"Updated: {original_title}", description="Updated description")
        print(f"Updated task {task_id} - '{original_title}' to 'Updated: {original_title}'\n")

def demo_toggle_task():
    """Demonstrate toggling task status"""
    print("=== TOGGLING TASK STATUS ===")
    tasks = task_store.get_all_tasks()
    if tasks:
        task_id = tasks[0].id
        task = task_store.get_task(task_id)
        new_status = "completed" if not task.is_completed else "pending"
        toggle_task_status(task_id)
        print(f"Toggled task {task_id} status to {new_status}\n")

def demo_delete_task():
    """Demonstrate deleting a task"""
    print("=== DELETING A TASK ===")
    tasks = task_store.get_all_tasks()
    if tasks:
        task_id = tasks[0].id
        task = task_store.get_task(task_id)
        delete_task(task_id)
        print(f"Deleted task {task_id} - '{task.title}'\n")

def main():
    print("TODO CLI APPLICATION - DEMONSTRATION")
    print("="*50)

    # Demo adding tasks
    demo_add_task()

    # Demo viewing tasks
    demo_view_tasks()

    # Demo updating task
    demo_update_task()

    # Demo viewing tasks again to see update
    demo_view_tasks()

    # Demo toggling status
    demo_toggle_task()

    # Demo viewing tasks again to see status change
    demo_view_tasks()

    # Demo deleting a task
    demo_delete_task()

    # Final view of remaining tasks
    print("=== FINAL TASK LIST ===")
    demo_view_tasks()

if __name__ == "__main__":
    main()