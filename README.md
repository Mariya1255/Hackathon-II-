# Todo In-Memory Python Console App

A simple command-line todo application that enables users to add, view, update, delete, and mark tasks as complete using an in-memory store. The application is built with Python standard library only, requiring no external dependencies.

## Features

- Add new tasks to your todo list
- View all tasks with completion status
- Update existing task descriptions
- Delete tasks you no longer need
- Mark tasks as complete/incomplete
- Clean, user-friendly command-line interface

## Prerequisites

- Python 3.13 or higher installed
- Command-line/terminal access

## Installation

```bash
# Clone repository (if not already done)
git clone <repo-url>
cd todo-app

# Verify Python version
python --version  # Should show Python 3.13.x or higher

# No dependencies required (standard library only)
# Optional: Install UV for development environment
pip install uv
```

## Running the Application

```bash
# From project root
python -m src.main
```

### Expected Startup
```
Welcome to Todo App!
Type 'help' for commands, 'exit' to quit.

todo>
```

## Basic Usage Example

### Adding Tasks

```
todo> add Buy groceries
✓ Task added: "Buy groceries"

todo> add Call mom
✓ Task added: "Call mom"

todo> add Write quarterly report
✓ Task added: "Write quarterly report"
```

### Viewing Tasks

```
todo> list
Todo List (3 tasks):
  1. [ ] Buy groceries
  2. [ ] Call mom
  3. [ ] Write quarterly report
```

### Marking Tasks Complete

```
todo> complete 1
✓ Task completed: 1

todo> list
Todo List (3 tasks):
  1. [X] Buy groceries
  2. [ ] Call mom
  3. [ ] Write quarterly report
```

### Updating Tasks

```
todo> update 2 Call mom at 5pm
✓ Task updated: 2 - "Call mom at 5pm"

todo> list
Todo List (3 tasks):
  1. [X] Buy groceries
  2. [ ] Call mom at 5pm
  3. [ ] Write quarterly report
```

### Deleting Tasks

```
todo> delete 3
✓ Task deleted: 3

todo> list
Todo List (2 tasks):
  1. [X] Buy groceries
  2. [ ] Call mom at 5pm
```

### Exiting

```
todo> exit
Goodbye!
```

## Command Reference

| Command | Arguments | Description | Example |
|---------|-----------|-------------|----------|
| `add` | `<description>` | Add a new task to the list | `add Buy milk` |
| `list` | (none) | Display all tasks | `list` |
| `update` | `<id>` `<description>` | Update task description | `update 1 Buy milk and eggs` |
| `delete` | `<id>` | Remove a task from the list | `delete 1` |
| `complete` | `<id>` | Mark task as complete | `complete 1` |
| `help` | (none) | Show all available commands | `help` |
| `exit` | (none) | Quit the application | `exit` |

## Understanding the Display

### Task List Format

```
Todo List (N tasks):
  1. [ ] Task description
  2. [X] Another task description
```

- **N**: Total number of tasks in the list
- **Number**: Task ID (used for update, delete, complete commands)
- **[ ]**: Incomplete task
- **[X]**: Completed task
- **Description**: Task content

### Legend

| Symbol | Meaning |
|--------|---------|
| `[ ]` | Task is incomplete (not yet done) |
| `[X]` | Task is complete |

## Error Handling

### Common Errors and Solutions

| Error | Cause | Solution |
|-------|-------|----------|
| `Task description cannot be empty` | `add` with no description | Provide a description: `add Buy groceries` |
| `Task ID not found: 999` | Invalid task ID | Use `list` to see valid IDs |
| `Invalid task ID: abc` | Non-numeric ID | Use the numeric task ID (e.g., `1`, `2`) |

## Tips

- Use `list` frequently to see your current tasks
- Task IDs are assigned sequentially starting from 1
- Deleted task IDs are not reused
- All data is stored in memory and lost when you exit
- Multi-word task descriptions work fine (no need for quotes)

## Limitations

- No data persistence (tasks lost when application exits)
- No undo functionality for deleted tasks
- Single user, single session only
- Maximum task description length: 1000 characters

## Getting Help

- Type `help` at any time to see all available commands
- Use `list` to view current tasks and their IDs
- All commands show success or error messages