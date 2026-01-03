"""Exception hierarchy for Todo application."""


class TodoError(Exception):
    """Base exception for all todo application errors."""

    def __init__(self, message: str):
        super().__init__(message)
        self.message = message


class ValidationError(TodoError):
    """
    Raised when input validation fails.

    Use cases:
    - Empty task description
    - Description exceeds length limit
    - Invalid input format
    """

    def __init__(self, message: str):
        super().__init__(message)
        self.message = message


class NotFoundError(TodoError):
    """
    Raised when requested resource doesn't exist.

    Use cases:
    - Task ID not found
    - Attempting to delete non-existent task
    - Attempting to update non-existent task
    """

    def __init__(self, message: str):
        super().__init__(message)
        self.message = message
