"""Display formatting for Todo CLI application."""

from typing import List, Optional

from ..models.task import Task


class TodoDisplay:
    """
    Handles output formatting and rendering for Todo application.
    """

    def welcome(self) -> str:
        """Generate welcome message."""
        return """Welcome to Todo App!
Type 'help' for commands, 'exit' to quit.

todo> """

    def farewell(self) -> str:
        """Generate farewell message."""
        return "Goodbye!"

    def task_list(self, tasks: List[Task]) -> str:
        """
        Format task list for display.

        Args:
            tasks: List of Task objects

        Returns:
            Formatted task list string
        """
        if not tasks:
            return "No tasks"

        lines = [f"Todo List ({len(tasks)} tasks):"]
        for task in tasks:
            status = "[X]" if task.completed else "[ ]"
            lines.append(f"  {task.id}. {status} {task.description}")
        return "\n".join(lines)

    def success_add(self, description: str) -> str:
        """Format success message for add command."""
        return f"[OK] Task added: \"{description}\""

    def success_update(self, task_id: int, description: str) -> str:
        """Format success message for update command."""
        return f"[OK] Task updated: {task_id} - \"{description}\""

    def success_delete(self, task_id: int) -> str:
        """Format success message for delete command."""
        return f"[OK] Task deleted: {task_id}"

    def success_complete(self, task_id: int) -> str:
        """Format success message for complete command."""
        return f"[OK] Task completed: {task_id}"

    def error(self, message: str) -> str:
        """Format error message."""
        return f"[ERROR] {message}"

    def help(self) -> str:
        """Generate help message with all commands."""
        return """Available commands:
  add <description>     Add a new task
  list                   Display all tasks
  update <id> <desc>     Update task description
  delete <id>             Delete a task
  complete <id>            Mark task as complete
  help                    Show this help message
  exit                    Quit to application

todo> """

    def prompt(self) -> str:
        """Generate command prompt."""
        return "todo> "
