# CLI Layer Interfaces

**Feature**: 001-console-todo-app
**Date**: 2026-01-02
**Purpose**: Define command-line interface contracts

## Command Structure

### Available Commands

| Command | Arguments | Description |
|---------|-----------|-------------|
| `add` | `<description>` | Add new task |
| `list` | (none) | Display all tasks |
| `update` | `<id>` `<description>` | Update task description |
| `delete` | `<id>` | Delete task |
| `complete` | `<id>` | Mark task as complete |
| `help` | (none) | Show available commands |
| `exit` | (none) | Quit application |

### Command Format

All commands follow this pattern:
- Command name (lowercase, no hyphens)
- Arguments separated by spaces
- No quoting required for multi-word descriptions

Examples:
```
add Buy groceries
update 2 Call mom at 5pm
delete 1
```

## Display Format

### Task List Output

```
Todo List (3 tasks):
  1. [ ] Buy groceries
  2. [X] Call mom
  3. [ ] Write report
```

**Format Breakdown**:
- Line 1: `Todo List (N tasks):` - Header with count
- Following lines: `  N. [STATUS] DESCRIPTION` - Each task
  - `N`: Task ID (right-aligned, 1-based)
  - `[ ]` or `[X]`: Completion status indicator
  - `DESCRIPTION`: Task description

### Legend

| Symbol | Meaning |
|--------|---------|
| `[ ]` | Incomplete task |
| `[X]` | Completed task |

### Success Messages

| Operation | Message Format | Example |
|-----------|----------------|---------|
| Add task | `✓ Task added: "description"` | `✓ Task added: "Buy groceries"` |
| Update task | `✓ Task updated: N - "description"` | `✓ Task updated: 2 - "Call mom at 5pm"` |
| Delete task | `✓ Task deleted: N` | `✓ Task deleted: 1` |
| Complete task | `✓ Task completed: N` | `✓ Task completed: 1` |

### Error Messages

| Error Type | Message Format | Example |
|------------|----------------|---------|
| Empty description | `✗ Error: Task description cannot be empty` | `✗ Error: Task description cannot be empty` |
| Task not found | `✗ Error: Task ID not found: N` | `✗ Error: Task ID not found: 999` |
| Invalid ID format | `✗ Error: Invalid task ID: value (must be a number)` | `✗ Error: Invalid task ID: abc (must be a number)` |
| Missing argument | `✗ Error: Missing required argument` | `✗ Error: Missing required argument` |

### Welcome Message

```
Welcome to Todo App!
Type 'help' for commands, 'exit' to quit.

todo>
```

### Help Display

```
Available commands:
  add <description>     Add a new task
  list                   Display all tasks
  update <id> <desc>     Update task description
  delete <id>             Delete a task
  complete <id>            Mark task as complete
  help                    Show this help message
  exit                    Quit the application
```

### Farewell Message

```
Goodbye!
```

## User Flow

### Application Startup

1. Application launches
2. Display welcome message
3. Show prompt (`todo>`)
4. Wait for user input

### Command Processing Loop

```
FOREVER:
  1. Display prompt: "todo>"
  2. Read user input
  3. Parse command and arguments
  4. Validate command exists
  5. Validate argument count
  6. Validate argument types
  7. Execute command logic
  8. Display result (success or error)
  9. Return to step 1 (unless exit command)
```

### Command-Specific Flows

#### Add Command

```
1. Parse: "add", "<description>"
2. Validate: description is non-empty
3. Call: service.add_task(description)
4. Display: success message with task description
```

#### List Command

```
1. Parse: "list" (no arguments)
2. Call: service.list_tasks()
3. Format tasks for display
4. Display: task list or "No tasks" message
```

#### Update Command

```
1. Parse: "update", "<id>", "<description>"
2. Validate: id is integer, description non-empty
3. Call: service.update_task(id, description)
4. Display: success message with task ID and new description
```

#### Delete Command

```
1. Parse: "delete", "<id>"
2. Validate: id is integer
3. Call: service.delete_task(id)
4. Display: success message with task ID
```

#### Complete Command

```
1. Parse: "complete", "<id>"
2. Validate: id is integer
3. Call: service.complete_task(id)
4. Display: success message with task ID
```

#### Help Command

```
1. Parse: "help" (no arguments)
2. Display: command list with descriptions
```

#### Exit Command

```
1. Parse: "exit" (no arguments)
2. Display: farewell message
3. Terminate application
```

### Application Shutdown

1. Exit command received
2. Display farewell message ("Goodbye!")
3. Terminate process

## Input Validation

### Command-Level Validation

- Command must exist in available commands list
- Argument count must match command requirements
- Arguments must have correct type (string/int as needed)

### Argument-Level Validation

- Task IDs must be positive integers
- Descriptions must be non-empty strings
- Descriptions must not exceed 1000 characters

### Validation Order

1. Command exists?
2. Correct argument count?
3. Correct argument types?
4. Service-level validation (business rules)
5. Display appropriate error message at first failure

## Error Recovery

### Error Handling Strategy

```
TRY:
  Parse and execute command
EXCEPT:
  ValidationError:
    Display specific validation error
    Return to prompt
  NotFoundError:
    Display "Task ID not found" error
    Return to prompt
  ValueError:
    Display "Invalid task ID" error
    Return to prompt
  Exception (unexpected):
    Display generic error message
    Return to prompt
```

### Graceful Degradation

- Parse errors don't crash application
- Invalid commands show help suggestion
- Invalid arguments show specific error
- All errors return to prompt for retry

## Command Aliases (Future Considerations)

Not included in Phase I, but potential additions:
- `ls` → `list`
- `rm` → `delete`
- `done` → `complete`
- `q` or `quit` → `exit`
