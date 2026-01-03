"""TaskStore - In-memory storage for tasks using dict-based collection."""

from typing import Dict, List, Optional

from ..models.task import Task
from ..exceptions import NotFoundError


class TaskStore:
    """
    In-memory storage for tasks using dict-based collection.
    Manages task lifecycle and provides query operations.
    """

    def __init__(self):
        """Initialize empty task store."""
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def add(self, description: str) -> Task:
        """
        Create and store new task.

        Args:
            description: Non-empty task description

        Returns:
            The newly created Task object
        """
        if not description or not description.strip():
            raise ValueError("Task description cannot be empty")

        task_id = self._next_id
        task = Task(task_id=task_id, description=description.strip(), completed=False)
        self._tasks[task_id] = task
        self._next_id += 1
        return task

    def get(self, task_id: int) -> Task:
        """
        Retrieve task by ID.

        Args:
            task_id: Task identifier

        Returns:
            The requested Task object

        Raises:
            NotFoundError: If task_id doesn't exist
        """
        if task_id not in self._tasks:
            raise NotFoundError(f"Task ID not found: {task_id}")
        return self._tasks[task_id]

    def update(self, task_id: int, description: str) -> Task:
        """
        Update task description.

        Args:
            task_id: Task identifier
            description: New non-empty description

        Returns:
            The updated Task object

        Raises:
            NotFoundError: If task_id doesn't exist
        """
        if task_id not in self._tasks:
            raise NotFoundError(f"Task ID not found: {task_id}")

        self._tasks[task_id].update_description(description)
        return self._tasks[task_id]

    def delete(self, task_id: int) -> None:
        """
        Remove task from storage.

        Args:
            task_id: Task identifier

        Raises:
            NotFoundError: If task_id doesn't exist
        """
        if task_id not in self._tasks:
            raise NotFoundError(f"Task ID not found: {task_id}")
        del self._tasks[task_id]

    def mark_complete(self, task_id: int) -> Task:
        """
        Mark task as complete.

        Args:
            task_id: Task identifier

        Returns:
            The updated Task object

        Raises:
            NotFoundError: If task_id doesn't exist
        """
        if task_id not in self._tasks:
            raise NotFoundError(f"Task ID not found: {task_id}")

        self._tasks[task_id].mark_complete()
        return self._tasks[task_id]

    def list_all(self) -> List[Task]:
        """
        Return all tasks in insertion order.

        Returns:
            List of Task objects (empty list if no tasks)
        """
        return sorted(self._tasks.values(), key=lambda t: t.id)

    def exists(self, task_id: int) -> bool:
        """
        Check if task ID exists.

        Args:
            task_id: Task identifier

        Returns:
            True if ID exists, False otherwise
        """
        return task_id in self._tasks
