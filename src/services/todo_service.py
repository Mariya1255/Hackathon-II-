"""TodoService - Business logic for Todo application."""

from typing import List, Optional

from ..models.task import Task
from ..storage.task_store import TaskStore
from ..exceptions import ValidationError, NotFoundError


class TodoService:
    """
    Coordinates todo operations between CLI and storage layers.
    Enforces business rules and validates operations.
    """

    def __init__(self):
        """Initialize service with empty task store."""
        self._store = TaskStore()

    def add_task(self, description: str) -> Task:
        """
        Create a new task with given description.

        Args:
            description: Non-empty string for task content

        Returns:
            The newly created Task object

        Raises:
            ValidationError: If description is empty or whitespace-only
        """
        if not description or not description.strip():
            raise ValidationError("Task description cannot be empty")

        if len(description) > 1000:
            raise ValidationError("Description too long (max 1000 characters)")

        return self._store.add(description.strip())

    def get_task(self, task_id: int) -> Task:
        """
        Retrieve a task by its ID.

        Args:
            task_id: Positive integer task identifier

        Returns:
            The requested Task object

        Raises:
            ValueError: If task_id is not positive integer
            NotFoundError: If task_id doesn't exist
        """
        if task_id <= 0:
            raise ValueError(f"Invalid task ID: {task_id} (must be positive)")

        return self._store.get(task_id)

    def update_task(self, task_id: int, description: str) -> Task:
        """
        Update description of an existing task.

        Args:
            task_id: Positive integer task identifier
            description: Non-empty string for new description

        Returns:
            The updated Task object

        Raises:
            ValueError: If task_id is not positive integer
            ValidationError: If description is invalid
            NotFoundError: If task_id doesn't exist
        """
        if task_id <= 0:
            raise ValueError(f"Invalid task ID: {task_id} (must be positive)")

        if not description or not description.strip():
            raise ValidationError("Task description cannot be empty")

        if len(description) > 1000:
            raise ValidationError("Description too long (max 1000 characters)")

        return self._store.update(task_id, description.strip())

    def delete_task(self, task_id: int) -> None:
        """
        Delete a task by its ID.

        Args:
            task_id: Positive integer task identifier

        Raises:
            ValueError: If task_id is not positive integer
            NotFoundError: If task_id doesn't exist
        """
        if task_id <= 0:
            raise ValueError(f"Invalid task ID: {task_id} (must be positive)")

        self._store.delete(task_id)

    def complete_task(self, task_id: int) -> Task:
        """
        Mark a task as complete.

        Args:
            task_id: Positive integer task identifier

        Returns:
            The updated Task object (marked as complete)

        Raises:
            ValueError: If task_id is not positive integer
            NotFoundError: If task_id doesn't exist
        """
        if task_id <= 0:
            raise ValueError(f"Invalid task ID: {task_id} (must be positive)")

        return self._store.mark_complete(task_id)

    def list_tasks(self) -> List[Task]:
        """
        Retrieve all tasks in insertion order.

        Returns:
            List of all Task objects (empty list if no tasks)
        """
        return self._store.list_all()
