"""
Manages CLI menu and user interaction for the todo CLI application.
Handles input prompts and formatted output, delegates logic to the engine layer.
"""

from src.engine import task_store, add_task
from src.utils import safe_input_with_default


class TodoInterface:
    """
    Handles the CLI menu and user interaction for the todo application.
    """

    def __init__(self):
        """Initialize the interface."""
        self.running = True

    def display_menu(self):
        """Display the main menu options."""
        print("\n" + "="*50)
        print("TODO CLI APPLICATION")
        print("="*50)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Toggle Task Status")
        print("6. Exit")
        print("-"*50)

    def get_user_choice(self):
        """Get and validate user menu choice."""
        try:
            choice = input("Enter your choice (1-6): ").strip()
            return choice
        except KeyboardInterrupt:
            print("\nExiting application...")
            return "6"  # Return exit option
        except EOFError:
            print("\nExiting application...")
            return "6"

    def add_task(self):
        """Handle adding a new task."""
        print("\n--- Add New Task ---")
        title = input("Enter task title: ").strip()

        if not title:
            print("Error: Task title cannot be empty.")
            return

        description = safe_input_with_default("Enter task description (optional): ", "")

        if add_task(title, description):
            print(f"Task '{title}' added successfully!")
        else:
            print("Failed to add task.")

    def view_tasks(self):
        """Handle viewing all tasks."""
        print("\n--- View All Tasks ---")
        tasks = task_store.get_all_tasks()

        if not tasks:
            print("No tasks found.")
            return

        print(f"\nTotal tasks: {len(tasks)}")
        for task in tasks:
            status_symbol = "[X]" if task.is_completed else "[ ]"
            print(f"{status_symbol} {task.id}. {task.title}")
            if task.description:
                print(f"   Description: {task.description}")
            print()

    def update_task(self):
        """Handle updating a task."""
        print("\n--- Update Task ---")
        task_id = self.safe_get_task_id("Enter task ID to update: ")
        if task_id is None:
            return

        # Check if task exists
        task = task_store.get_task(task_id)
        if task is None:
            print(f"Error: Task with ID {task_id} not found.")
            return

        print(f"Current task: {task.title}")
        if task.description:
            print(f"Current description: {task.description}")

        new_title = safe_input_with_default(f"Enter new title (current: '{task.title}'): ", task.title)
        new_description = safe_input_with_default(f"Enter new description (current: '{task.description}'): ", task.description)

        success = task_store.update_task(task_id, new_title if new_title != task.title else None,
                                        new_description if new_description != task.description else None)

        if success:
            print("Task updated successfully!")
        else:
            print("Failed to update task.")

    def delete_task(self):
        """Handle deleting a task."""
        print("\n--- Delete Task ---")
        task_id = self.safe_get_task_id("Enter task ID to delete: ")
        if task_id is None:
            return

        # Confirm deletion
        task = task_store.get_task(task_id)
        if task is None:
            print(f"Error: Task with ID {task_id} not found.")
            return

        confirm = input(f"Are you sure you want to delete task '{task.title}'? (y/N): ").strip().lower()
        if confirm in ['y', 'yes']:
            if task_store.delete_task(task_id):
                print("Task deleted successfully!")
            else:
                print("Failed to delete task.")
        else:
            print("Deletion cancelled.")

    def toggle_task_status(self):
        """Handle toggling task status."""
        print("\n--- Toggle Task Status ---")
        task_id = self.safe_get_task_id("Enter task ID to toggle status: ")
        if task_id is None:
            return

        # Check if task exists
        task = task_store.get_task(task_id)
        if task is None:
            print(f"Error: Task with ID {task_id} not found.")
            return

        success = task_store.toggle_task_status(task_id)
        if success:
            new_status = "completed" if task.is_completed else "pending"
            print(f"Task status updated to {new_status}!")
        else:
            print("Failed to toggle task status.")

    def safe_get_task_id(self, prompt: str):
        """Safely get a task ID from user input."""
        try:
            task_id_input = input(prompt).strip()
            if not task_id_input:
                print("Error: Task ID cannot be empty.")
                return None

            task_id = int(task_id_input)
            if task_id <= 0:
                print("Error: Task ID must be a positive number.")
                return None

            return task_id
        except ValueError:
            print("Error: Please enter a valid number for task ID.")
            return None
        except KeyboardInterrupt:
            print("\nOperation cancelled.")
            return None

    def run(self):
        """Run the main application loop."""
        print("Welcome to the Todo CLI Application!")
        print("Manage your tasks efficiently with this simple interface.")

        while self.running:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.view_tasks()
            elif choice == "3":
                self.update_task()
            elif choice == "4":
                self.delete_task()
            elif choice == "5":
                self.toggle_task_status()
            elif choice == "6":
                print("\nThank you for using the Todo CLI Application!")
                self.running = False
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")

            if self.running:
                input("\nPress Enter to continue...")