"""
Main application entry point for the todo CLI application.
Initializes components and runs the main execution loop.
"""

from src.interface import TodoInterface


class TodoApplication:
    """
    Main application class that initializes components and runs the CLI interface.
    """

    def __init__(self):
        """Initialize the application components."""
        self.interface = TodoInterface()

    def run(self):
        """Run the main application loop."""
        self.interface.run()


def main():
    """Application entry point."""
    app = TodoApplication()
    app.run()


if __name__ == "__main__":
    main()
