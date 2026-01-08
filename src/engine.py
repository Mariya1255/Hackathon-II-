"""
Core business logic for the todo CLI application.
Contains the TaskStore class for in-memory storage and operations.
"""

from typing import List, Optional, Dict
from src.models import Task


class TaskStore:
    """
    In-memory storage for tasks with operations to add, remove, update, and view tasks.
    """

    def __init__(self):
        """Initialize the task store with an empty list and ID counter."""
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def get_next_id(self) -> int:
        """Get the next available ID and increment the counter."""
        current_id = self._next_id
        self._next_id += 1
        return current_id

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task to the store.

        Args:
            title: The task title
            description: The task description (optional)

        Returns:
            The created Task object
        """
        task_id = self.get_next_id()
        # Task(id, title, description, status)
        task = Task(task_id, title, description, "pending")
        self._tasks[task_id] = task
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The Task object if found, None otherwise
        """
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the store.

        Returns:
            List of all Task objects
        """
        return list(self._tasks.values())

    def update_task(self, task_id: int, title: Optional[str] = None,
                   description: Optional[str] = None) -> bool:
        """
        Update a task's title and/or description.

        Args:
            task_id: The ID of the task to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            True if the task was updated, False if the task doesn't exist
        """
        if task_id not in self._tasks:
            return False

        task = self._tasks[task_id]

        if title is not None:
            task.title = title
        if description is not None:
            task.description = description

        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was deleted, False if the task doesn't exist
        """
        if task_id not in self._tasks:
            return False

        del self._tasks[task_id]
        return True

    def toggle_task_status(self, task_id: int) -> bool:
        """
        Toggle a task's status between pending and completed.

        Args:
            task_id: The ID of the task to toggle

        Returns:
            True if the task status was toggled, False if the task doesn't exist
        """
        if task_id not in self._tasks:
            return False

        task = self._tasks[task_id]
        if task.is_completed:
            task.mark_pending()
        else:
            task.mark_completed()

        return True

    def get_task_count(self) -> int:
        """
        Get the total number of tasks.

        Returns:
            The number of tasks in the store
        """
        return len(self._tasks)


# Global TaskStore instance for the application
task_store = TaskStore()


def add_task(title: str, description: str = "") -> bool:
    """
    Standalone function to add a task to the store.

    Args:
        title: The task title
        description: The task description (optional)

    Returns:
        True if the task was added successfully, False otherwise
    """
    try:
        if not title.strip():
            print("Error: Task title cannot be empty.")
            return False

        task_store.add_task(title=title, description=description)
        return True
    except Exception as e:
        print(f"Error adding task: {str(e)}")
        return False


def update_task(task_id: int, title: str = None, description: str = None) -> bool:
    """
    Standalone function to update a task.

    Args:
        task_id: The ID of the task to update
        title: New title (optional)
        description: New description (optional)

    Returns:
        True if the task was updated successfully, False otherwise
    """
    try:
        return task_store.update_task(task_id, title, description)
    except Exception as e:
        print(f"Error updating task: {str(e)}")
        return False


def toggle_task_status(task_id: int) -> bool:
    """
    Standalone function to toggle a task's status.

    Args:
        task_id: The ID of the task to toggle

    Returns:
        True if the task status was toggled successfully, False otherwise
    """
    try:
        return task_store.toggle_task_status(task_id)
    except Exception as e:
        print(f"Error toggling task status: {str(e)}")
        return False


def delete_task(task_id: int) -> bool:
    """
    Standalone function to delete a task.

    Args:
        task_id: The ID of the task to delete

    Returns:
        True if the task was deleted successfully, False otherwise
    """
    try:
        return task_store.delete_task(task_id)
    except Exception as e:
        print(f"Error deleting task: {str(e)}")
        return False


def get_next_task_id() -> int:
    """
    Get the next available task ID.
    This function provides access to the global ID counter.

    Returns:
        The next available task ID
    """
    return task_store.get_next_id()