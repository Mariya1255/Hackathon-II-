"""Task entity for Todo application."""

from typing import Optional


class Task:
    """
    Represents a single task in the todo list.

    Attributes:
        id (int): Unique identifier (auto-generated)
        description (str): Task content (user-provided)
        completed (bool): Completion status (default: False)
    """

    def __init__(self, task_id: int, description: str, completed: bool = False):
        """
        Initialize a Task.

        Args:
            task_id: Unique identifier for this task
            description: Non-empty task description
            completed: Initial completion status (default: False)
        """
        if not description or not description.strip():
            raise ValueError("Task description cannot be empty")

        self._id = task_id  # Immutable
        self._description = description.strip()
        self._completed = completed

    @property
    def id(self) -> int:
        """Get task identifier (immutable)."""
        return self._id

    @property
    def description(self) -> str:
        """Get task description."""
        return self._description

    @property
    def completed(self) -> bool:
        """Get task completion status."""
        return self._completed

    def mark_complete(self) -> None:
        """Mark task as completed."""
        self._completed = True

    def mark_incomplete(self) -> None:
        """Mark task as incomplete."""
        self._completed = False

    def update_description(self, new_description: str) -> None:
        """
        Update task description.

        Args:
            new_description: New non-empty description
        """
        if not new_description or not new_description.strip():
            raise ValueError("Task description cannot be empty")
        self._description = new_description.strip()

    def __repr__(self) -> str:
        """String representation for debugging."""
        status = "[X]" if self._completed else "[ ]"
        return f"Task(id={self._id}, {status} {self._description!r})"
