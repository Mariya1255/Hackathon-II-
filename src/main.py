"""Main entry point for Todo Console Application."""

import sys

from .cli.commands import TodoCommands


def main():
    """Run the Todo CLI application."""
    try:
        app = TodoCommands()
        app.cmdloop()
    except KeyboardInterrupt:
        print("\nGoodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"[ERROR] An unexpected error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
