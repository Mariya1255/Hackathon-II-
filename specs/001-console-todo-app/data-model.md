# Data Model Design

**Feature**: 001-console-todo-app
**Date**: 2026-01-02
**Purpose**: Define domain entities and storage structure

## Task Entity

```python
class Task:
    """
    Represents a single task in the todo list.

    Attributes:
        id (int): Unique identifier (auto-generated)
        description (str): Task content (user-provided)
        completed (bool): Completion status (default: False)
    """
```

### Invariants

- `id` is immutable after creation
- `description` is non-empty string (trimmed)
- `completed` is boolean
- Tasks are created in incomplete state (completed=False)

### Methods

```python
def mark_complete(self) -> None:
    """Sets completed to True."""

def mark_incomplete(self) -> None:
    """Sets completed to False."""

def update_description(self, new_description: str) -> None:
    """Updates description with new non-empty string."""
```

### Usage Example

```python
task = Task(id=1, description="Buy groceries", completed=False)
task.mark_complete()  # Sets completed=True
task.update_description("Buy groceries (milk, eggs)")  # Updates description
```

## TaskStore (Storage Layer)

```python
class TaskStore:
    """
    In-memory storage for tasks using dict-based collection.
    Manages task lifecycle and provides query operations.
    """
```

### Storage Structure

```python
{
    1: Task(id=1, description="Buy groceries", completed=False),
    2: Task(id=2, description="Call mom", completed=True),
    3: Task(id=3, description="Write report", completed=False),
}
```

### Attributes

- `_tasks` (Dict[int, Task]): Internal dict storage
- `_next_id` (int): Auto-incrementing ID counter

### Methods

```python
def add(self, description: str) -> Task:
    """
    Creates and stores new task.
    Returns: The newly created Task object.
    """

def get(self, task_id: int) -> Task:
    """
    Retrieves task by ID.
    Raises: NotFoundError if ID doesn't exist.
    Returns: The requested Task object.
    """

def update(self, task_id: int, description: str) -> Task:
    """
    Updates task description.
    Raises: NotFoundError if ID doesn't exist.
    Returns: The updated Task object.
    """

def delete(self, task_id: int) -> None:
    """
    Removes task from storage.
    Raises: NotFoundError if ID doesn't exist.
    """

def mark_complete(self, task_id: int) -> Task:
    """
    Marks task as complete.
    Raises: NotFoundError if ID doesn't exist.
    Returns: The updated Task object.
    """

def list_all(self) -> List[Task]:
    """
    Returns all tasks in insertion order.
    Returns: List of Task objects.
    """

def exists(self, task_id: int) -> bool:
    """
    Checks if task ID exists.
    Returns: True if ID exists, False otherwise.
    """
```

### Invariants

- Task IDs are unique and sequential (1, 2, 3, ...)
- Empty store returns empty list from `list_all()`
- Deleted IDs are not reused
- `_next_id` always points to the next available ID

### Usage Example

```python
store = TaskStore()
task1 = store.add("Buy groceries")  # id=1
task2 = store.add("Call mom")  # id=2

tasks = store.list_all()  # Returns [task1, task2]
updated = store.update(2, "Call mom at 5pm")

store.mark_complete(1)
store.delete(2)

tasks = store.list_all()  # Returns [task1 (completed)]
```

## Type Hints

All methods will include type hints for clarity:

```python
from typing import List, Dict, Optional

class Task:
    id: int
    description: str
    completed: bool

class TaskStore:
    _tasks: Dict[int, Task]
    _next_id: int
```
