"""CLI commands for Todo application using cmd.Cmd."""

import cmd
import sys

from ..services.todo_service import TodoService
from ..exceptions import TodoError, ValidationError, NotFoundError
from .display import TodoDisplay


class TodoCommands(cmd.Cmd):
    """
    Interactive command-line interface for Todo application.
    Uses Python's cmd.Cmd for menu-driven interface.
    """

    intro = TodoDisplay().welcome()
    prompt = TodoDisplay().prompt()

    def __init__(self):
        """Initialize CLI with service and display handlers."""
        super().__init__()
        self.service = TodoService()
        self.display = TodoDisplay()

    # Command: add <description>

    def do_add(self, arg: str) -> None:
        """
        Add a new task.

        Usage: add <description>
        """
        try:
            if not arg or not arg.strip():
                raise ValidationError("Task description cannot be empty")

            task = self.service.add_task(arg)
            print(self.display.success_add(task.description))

        except (TodoError, ValueError) as e:
            print(self.display.error(str(e)))

    def help_add(self) -> None:
        """Show help for add command."""
        print("Add a new task")
        print("Usage: add <description>")
        print("Example: add Buy groceries")

    # Command: list

    def do_list(self, arg: str) -> None:
        """
        Display all tasks.

        Usage: list
        """
        try:
            tasks = self.service.list_tasks()
            print(self.display.task_list(tasks))

        except TodoError as e:
            print(self.display.error(str(e)))

    def help_list(self) -> None:
        """Show help for list command."""
        print("Display all tasks")
        print("Usage: list")

    # Command: update <id> <description>

    def do_update(self, arg: str) -> None:
        """
        Update task description.

        Usage: update <id> <description>
        """
        try:
            parts = arg.strip().split(None, 1)
            if len(parts) < 2:
                raise ValueError("Missing arguments. Usage: update <id> <description>")

            task_id_str = parts[0]
            description = parts[1]

            try:
                task_id = int(task_id_str)
            except ValueError:
                raise ValueError(f"Invalid task ID: {task_id_str} (must be a number)")

            task = self.service.update_task(task_id, description)
            print(self.display.success_update(task.id, task.description))

        except (TodoError, ValueError) as e:
            print(self.display.error(str(e)))

    def help_update(self) -> None:
        """Show help for update command."""
        print("Update task description")
        print("Usage: update <id> <description>")
        print("Example: update 1 Buy groceries (milk, eggs)")

    # Command: delete <id>

    def do_delete(self, arg: str) -> None:
        """
        Delete a task.

        Usage: delete <id>
        """
        try:
            if not arg or not arg.strip():
                raise ValueError("Missing task ID. Usage: delete <id>")

            try:
                task_id = int(arg.strip())
            except ValueError:
                raise ValueError(f"Invalid task ID: {arg.strip()} (must be a number)")

            self.service.delete_task(task_id)
            print(self.display.success_delete(task_id))

        except (TodoError, ValueError) as e:
            print(self.display.error(str(e)))

    def help_delete(self) -> None:
        """Show help for delete command."""
        print("Delete a task")
        print("Usage: delete <id>")
        print("Example: delete 1")

    # Command: complete <id>

    def do_complete(self, arg: str) -> None:
        """
        Mark task as complete.

        Usage: complete <id>
        """
        try:
            if not arg or not arg.strip():
                raise ValueError("Missing task ID. Usage: complete <id>")

            try:
                task_id = int(arg.strip())
            except ValueError:
                raise ValueError(f"Invalid task ID: {arg.strip()} (must be a number)")

            task = self.service.complete_task(task_id)
            print(self.display.success_complete(task.id))

        except (TodoError, ValueError) as e:
            print(self.display.error(str(e)))

    def help_complete(self) -> None:
        """Show help for complete command."""
        print("Mark task as complete")
        print("Usage: complete <id>")
        print("Example: complete 1")

    # Command: help

    def do_help(self, arg: str) -> None:
        """
        Show available commands.

        Usage: help
        """
        print(self.display.help())

    # Command: exit

    def do_exit(self, arg: str) -> bool:
        """
        Quit the application.

        Usage: exit
        """
        print(self.display.farewell())
        return True  # Return True to exit cmd.Cmd loop

    def help_exit(self) -> None:
        """Show help for exit command."""
        print("Quit the application")
        print("Usage: exit")

    # Default handler for unknown commands

    def default(self, line: str) -> None:
        """Handle unknown commands."""
        print(self.display.error(f"Unknown command: {line}. Type 'help' for available commands."))
