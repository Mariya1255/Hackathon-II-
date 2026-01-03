# Error Handling Strategy

**Feature**: 001-console-todo-app
**Date**: 2026-01-02
**Purpose**: Define exception hierarchy and error handling flow

## Exception Hierarchy

```python
class TodoError(Exception):
    """Base exception for all todo application errors."""
    pass


class ValidationError(TodoError):
    """
    Raised when input validation fails.

    Use cases:
    - Empty task description
    - Description exceeds length limit
    - Invalid input format
    """
    pass


class NotFoundError(TodoError):
    """
    Raised when requested resource doesn't exist.

    Use cases:
    - Task ID not found
    - Attempting to delete non-existent task
    - Attempting to update non-existent task
    """
    pass
```

## Error Scenarios

### By Layer

#### CLI Layer Errors

| Scenario | Error Type | Message | Action |
|----------|------------|---------|--------|
| Unknown command | (Custom) | `✗ Error: Unknown command 'foo'` | Show help suggestion |
| Missing argument | ValueError | `✗ Error: Missing required argument` | Show command usage |
| Too many arguments | ValueError | `✗ Error: Too many arguments` | Show command usage |
| Invalid integer format | ValueError | `✗ Error: Invalid task ID: abc (must be a number)` | Return to prompt |

#### Service Layer Errors

| Scenario | Error Type | Message | Action |
|----------|------------|---------|--------|
| Empty description | ValidationError | `✗ Error: Task description cannot be empty` | Return to prompt |
| Description too long | ValidationError | `✗ Error: Description too long (max 1000 characters)` | Return to prompt |
| Task ID not found | NotFoundError | `✗ Error: Task ID not found: 999` | Return to prompt |
| Invalid task ID (non-positive) | ValueError | `✗ Error: Invalid task ID: 0 (must be positive)` | Return to prompt |

#### Storage Layer Errors

| Scenario | Error Type | Message | Action |
|----------|------------|---------|--------|
| Task ID not found | NotFoundError | Propagated to service layer | Handled by service layer |

### By Command

#### add

| Condition | Error Type | Message |
|-----------|------------|---------|
| No description | ValidationError | `✗ Error: Task description cannot be empty` |
| Description is only whitespace | ValidationError | `✗ Error: Task description cannot be empty` |
| Description >1000 chars | ValidationError | `✗ Error: Description too long (max 1000 characters)` |

#### list

| Condition | Error Type | Message |
|-----------|------------|---------|
| None (empty list is valid) | N/A | `No tasks` (informational, not error) |

#### update

| Condition | Error Type | Message |
|-----------|------------|---------|
| Invalid ID format | ValueError | `✗ Error: Invalid task ID: abc (must be a number)` |
| Task ID not found | NotFoundError | `✗ Error: Task ID not found: 999` |
| No description | ValidationError | `✗ Error: Task description cannot be empty` |
| Description is only whitespace | ValidationError | `✗ Error: Task description cannot be empty` |
| Description >1000 chars | ValidationError | `✗ Error: Description too long (max 1000 characters)` |

#### delete

| Condition | Error Type | Message |
|-----------|------------|---------|
| Invalid ID format | ValueError | `✗ Error: Invalid task ID: abc (must be a number)` |
| Task ID not found | NotFoundError | `✗ Error: Task ID not found: 999` |

#### complete

| Condition | Error Type | Message |
|-----------|------------|---------|
| Invalid ID format | ValueError | `✗ Error: Invalid task ID: abc (must be a number)` |
| Task ID not found | NotFoundError | `✗ Error: Task ID not found: 999` |

## Error Handling Flow

### CLI Layer (catches all exceptions)

```python
def handle_command(self, command_line: str) -> None:
    try:
        # Parse and execute command
        self.execute_command(command_line)
    except ValidationError as e:
        self.display_error(str(e))
    except NotFoundError as e:
        self.display_error(str(e))
    except ValueError as e:
        self.display_error(f"✗ Error: {e}")
    except Exception as e:
        # Unexpected error - log and show generic message
        self.display_error(f"✗ Error: An unexpected error occurred")
        # Log for debugging: print(f"Debug: {e}", file=sys.stderr)
```

### Service Layer (raises specific exceptions)

```python
def add_task(self, description: str) -> Task:
    # Validation
    if not description or not description.strip():
        raise ValidationError("Task description cannot be empty")

    if len(description) > 1000:
        raise ValidationError("Description too long (max 1000 characters)")

    # Business logic
    return self.store.add(description.strip())
```

### Storage Layer (validates before operations)

```python
def get(self, task_id: int) -> Task:
    if task_id not in self._tasks:
        raise NotFoundError(f"Task ID not found: {task_id}")
    return self._tasks[task_id]
```

## Error Message Format

### Prefix Convention

All error messages use consistent prefix:
- `✗ Error: ` for errors
- `✓ ` for success
- No prefix for informational messages

### Message Style

- Clear and specific (no generic "Error occurred")
- Actionable (tells user what to do)
- User-friendly (no technical jargon)
- Consistent formatting

### Examples

**Good**:
```
✗ Error: Task ID not found: 999
✗ Error: Task description cannot be empty
✗ Error: Invalid task ID: abc (must be a number)
```

**Bad** (don't use):
```
✗ Error: Failed
✗ Error: Something went wrong
✗ Error: Exception occurred
```

## Edge Case Handling

### Empty Task List

```
todo> list
No tasks

todo>
```

### Empty Description

```
todo> add
✗ Error: Task description cannot be empty

todo> add
✗ Error: Task description cannot be empty

todo> add
✗ Error: Task description cannot be empty
```

### Non-Existent Task

```
todo> delete 999
✗ Error: Task ID not found: 999

todo> update 999 New description
✗ Error: Task ID not found: 999

todo> complete 999
✗ Error: Task ID not found: 999
```

### Invalid ID Format

```
todo> delete abc
✗ Error: Invalid task ID: abc (must be a number)

todo> delete -1
✗ Error: Invalid task ID: -1 (must be positive)

todo> delete 1.5
✗ Error: Invalid task ID: 1.5 (must be a number)
```

### Description Length Limit

```
todo> add <1001-character string>
✗ Error: Description too long (max 1000 characters)
```

## Recovery Strategy

### After Any Error

1. Display error message
2. Return to prompt (`todo>`)
3. Application continues running
4. User can retry command

### User Guidance

After certain errors, provide guidance:
- Unknown command: "Type 'help' for commands"
- Missing argument: "Usage: <command> <args>"

Example:
```
todo> foo
✗ Error: Unknown command 'foo'. Type 'help' for commands.

todo>
```

## Error Prevention

### Input Sanitization

```python
def sanitize_description(description: str) -> str:
    """Remove leading/trailing whitespace."""
    return description.strip()

def validate_task_id(task_id_str: str) -> int:
    """Validate and convert task ID string to int."""
    try:
        task_id = int(task_id_str)
        if task_id <= 0:
            raise ValueError("Task ID must be positive")
        return task_id
    except ValueError:
        raise ValueError(f"Invalid task ID: {task_id_str} (must be a number)")
```

### Pre-Flight Checks

```python
def can_add_task(description: str) -> bool:
    """Check if task can be added before attempting."""
    return bool(description and description.strip())

def can_update_task(task_id: int, description: str) -> bool:
    """Check if task can be updated before attempting."""
    return bool(task_id > 0 and description and description.strip())
```

## Logging (Optional for Debugging)

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filename='todo_app.log'
)

def handle_error(self, error: Exception):
    logging.error(f"Error occurred: {error}", exc_info=True)
    self.display_error(f"✗ Error: An unexpected error occurred")
```

Note: Logging is optional and not required by spec. Use only for debugging purposes.
