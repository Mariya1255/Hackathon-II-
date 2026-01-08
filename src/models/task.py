"""Task data model for the todo CLI application."""

from typing import Optional


class Task:
    """
    Represents a single todo task with id, title, description, and status.
    """

    def __init__(self, id: int, title: str, description: str = "", status: str = "pending"):
        """
        Initialize a Task.

        Args:
            id: Unique identifier for this task
            title: Task title
            description: Task description (optional, defaults to empty string)
            status: Task status, either 'pending' or 'completed' (defaults to 'pending')
        """
        # Validate inputs
        if not isinstance(id, int) or id <= 0:
            raise ValueError(f"Task ID must be a positive integer, got {id}")

        if not isinstance(title, str):
            raise ValueError(f"Task title must be a string, got {type(title)}")

        if not isinstance(description, str):
            raise ValueError(f"Task description must be a string, got {type(description)}")

        if status not in ["pending", "completed"]:
            raise ValueError(f"Task status must be 'pending' or 'completed', got '{status}'")

        self._id = id
        self._title = title
        self._description = description
        self._status = status

    @property
    def id(self) -> int:
        """Get task identifier."""
        return self._id

    @property
    def title(self) -> str:
        """Get task title."""
        return self._title

    @title.setter
    def title(self, value: str) -> None:
        """Set task title."""
        if not isinstance(value, str):
            raise ValueError(f"Task title must be a string, got {type(value)}")
        self._title = value

    @property
    def description(self) -> str:
        """Get task description."""
        return self._description

    @description.setter
    def description(self, value: str) -> None:
        """Set task description."""
        if not isinstance(value, str):
            raise ValueError(f"Task description must be a string, got {type(value)}")
        self._description = value

    @property
    def status(self) -> str:
        """Get task status."""
        return self._status

    @status.setter
    def status(self, value: str) -> None:
        """Set task status."""
        if value not in ["pending", "completed"]:
            raise ValueError(f"Task status must be 'pending' or 'completed', got '{value}'")
        self._status = value

    @property
    def is_completed(self) -> bool:
        """Return True if the task is completed."""
        return self._status == "completed"

    def mark_completed(self) -> None:
        """Mark the task as completed."""
        self._status = "completed"

    def mark_pending(self) -> None:
        """Mark the task as pending."""
        self._status = "pending"

    def to_dict(self) -> dict:
        """Convert the task to a dictionary representation."""
        return {
            "id": self._id,
            "title": self._title,
            "description": self._description,
            "status": self._status
        }

    def __str__(self) -> str:
        """String representation of the task."""
        status_symbol = "[X]" if self.is_completed else "[ ]"
        return f"{status_symbol} {self._id}. {self._title}\n   {self._description}"

    def __repr__(self) -> str:
        """String representation for debugging."""
        return f"Task(id={self._id}, title={self._title!r}, description={self._description!r}, status={self._status!r})"
