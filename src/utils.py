"""
Utility functions for the todo CLI application.
Contains error handling utilities for graceful input handling.
"""

from typing import Any, Callable, Optional


def safe_int_input(prompt: str, error_message: str = "Invalid input. Please enter a valid number.") -> Optional[int]:
    """
    Safely get an integer input from the user with error handling.

    Args:
        prompt: The input prompt to display
        error_message: The error message to show on invalid input

    Returns:
        The integer value entered by the user, or None if input is invalid
    """
    try:
        user_input = input(prompt)
        return int(user_input)
    except ValueError:
        print(error_message)
        return None
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        return None


def safe_input_with_default(prompt: str, default_value: str = "") -> str:
    """
    Get user input with a default value if the user presses Enter without typing.

    Args:
        prompt: The input prompt to display
        default_value: The default value to return if input is empty

    Returns:
        The user input or the default value if input is empty
    """
    try:
        user_input = input(prompt)
        return user_input if user_input.strip() else default_value
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        return default_value


def validate_task_id(task_id: int) -> bool:
    """
    Validate that a task ID is positive.

    Args:
        task_id: The task ID to validate

    Returns:
        True if the task ID is valid, False otherwise
    """
    return isinstance(task_id, int) and task_id > 0


def validate_task_title(title: str) -> bool:
    """
    Validate that a task title is not empty after stripping whitespace.

    Args:
        title: The task title to validate

    Returns:
        True if the title is valid, False otherwise
    """
    return isinstance(title, str) and bool(title.strip())


def validate_task_status(status: str) -> bool:
    """
    Validate that a task status is either 'pending' or 'completed'.

    Args:
        status: The task status to validate

    Returns:
        True if the status is valid, False otherwise
    """
    return status in ["pending", "completed"]


def safe_execute(func: Callable, *args, error_message: str = "An error occurred during execution.") -> Any:
    """
    Safely execute a function with error handling.

    Args:
        func: The function to execute
        *args: Arguments to pass to the function
        error_message: The error message to show if execution fails

    Returns:
        The result of the function execution, or None if an error occurs
    """
    try:
        return func(*args)
    except Exception as e:
        print(f"{error_message} Details: {str(e)}")
        return None