# Service Layer Interfaces

**Feature**: 001-console-todo-app
**Date**: 2026-01-02
**Purpose**: Define business logic layer contracts

## TodoService Interface

```python
class TodoService:
    """
    Coordinates todo operations between CLI and storage layers.
    Enforces business rules and validates operations.
    """
```

### Dependencies

- `TaskStore`: In-memory storage for task persistence
- `Task`: Domain entity for representing tasks

### Methods

#### add_task

```python
def add_task(self, description: str) -> Task:
    """
    Creates a new task with the given description.

    Args:
        description: Non-empty string for task content

    Returns:
        The newly created Task object

    Raises:
        ValidationError: If description is empty or whitespace-only
    """
```

**Validation Rules**:
- Description must be non-empty after `strip()`
- Description must not exceed 1000 characters

**Success Path**:
1. Validate description (non-empty, <=1000 chars)
2. Call `TaskStore.add(description)`
3. Return newly created Task

#### get_task

```python
def get_task(self, task_id: int) -> Task:
    """
    Retrieves a task by its ID.

    Args:
        task_id: Positive integer task identifier

    Returns:
        The requested Task object

    Raises:
        ValueError: If task_id is not positive integer
        NotFoundError: If task_id doesn't exist
    """
```

**Validation Rules**:
- task_id must be positive integer (>0)

**Success Path**:
1. Validate task_id is positive integer
2. Call `TaskStore.get(task_id)`
3. Return Task object

#### update_task

```python
def update_task(self, task_id: int, description: str) -> Task:
    """
    Updates the description of an existing task.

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
```

**Validation Rules**:
- task_id must be positive integer (>0)
- Description must be non-empty after `strip()`
- Description must not exceed 1000 characters

**Success Path**:
1. Validate task_id and description
2. Call `TaskStore.update(task_id, description)`
3. Return updated Task

#### delete_task

```python
def delete_task(self, task_id: int) -> None:
    """
    Deletes a task by its ID.

    Args:
        task_id: Positive integer task identifier

    Raises:
        ValueError: If task_id is not positive integer
        NotFoundError: If task_id doesn't exist
    """
```

**Validation Rules**:
- task_id must be positive integer (>0)

**Success Path**:
1. Validate task_id is positive integer
2. Call `TaskStore.delete(task_id)`
3. Return None (implicitly)

#### complete_task

```python
def complete_task(self, task_id: int) -> Task:
    """
    Marks a task as complete.

    Args:
        task_id: Positive integer task identifier

    Returns:
        The updated Task object (marked as complete)

    Raises:
        ValueError: If task_id is not positive integer
        NotFoundError: If task_id doesn't exist
    """
```

**Validation Rules**:
- task_id must be positive integer (>0)

**Success Path**:
1. Validate task_id is positive integer
2. Call `TaskStore.mark_complete(task_id)`
3. Return updated Task

#### list_tasks

```python
def list_tasks(self) -> List[Task]:
    """
    Retrieves all tasks in insertion order.

    Returns:
        List of all Task objects (empty list if no tasks)
    """
```

**Validation Rules**:
- None (no validation required)

**Success Path**:
1. Call `TaskStore.list_all()`
2. Return list of Tasks

## Usage Example

```python
# Initialize service
store = TaskStore()
service = TodoService(store)

# Add tasks
task1 = service.add_task("Buy groceries")
task2 = service.add_task("Call mom")

# List all tasks
tasks = service.list_tasks()  # Returns [task1, task2]

# Update task
updated = service.update_task(2, "Call mom at 5pm")

# Complete task
completed = service.complete_task(1)

# Delete task
service.delete_task(2)

# Get specific task
task = service.get_task(1)
```

## Error Handling Strategy

### Exception Hierarchy

```python
class TodoError(Exception):
    """Base exception for all todo application errors"""
    pass

class ValidationError(TodoError):
    """Raised when input validation fails"""
    pass

class NotFoundError(TodoError):
    """Raised when requested resource doesn't exist"""
    pass
```

### Error Propagation

1. **Validation Failures**: Service raises `ValidationError`
2. **Not Found**: Service raises `NotFoundError`
3. **Invalid Input Type**: Service raises `ValueError`

### Expected Errors

| Method | Error Condition | Exception |
|--------|----------------|------------|
| `add_task` | Empty description | `ValidationError` |
| `add_task` | Description >1000 chars | `ValidationError` |
| `get_task` | Invalid task_id format | `ValueError` |
| `get_task` | Task not found | `NotFoundError` |
| `update_task` | Empty description | `ValidationError` |
| `update_task` | Task not found | `NotFoundError` |
| `delete_task` | Invalid task_id format | `ValueError` |
| `delete_task` | Task not found | `NotFoundError` |
| `complete_task` | Invalid task_id format | `ValueError` |
| `complete_task` | Task not found | `NotFoundError` |
