# Phase 1 In-Memory Todo CLI Application

A command-line interface application for managing todo tasks entirely in memory. This application allows users to add, view, update, delete, and toggle the status of tasks without any persistent storage.

## Features

- Add tasks with unique IDs, titles, and descriptions
- View all tasks in a formatted list with status indicators
- Update task titles and/or descriptions
- Delete tasks by ID
- Toggle task status between pending and completed
- Robust error handling for invalid inputs
- Clean, modular architecture with separation of concepts

## Requirements

- Python 3.13+
- `uv` package manager

## Installation

1. Clone the repository
2. Install dependencies: `uv sync`
3. Run the application: `uv run python main.py`

## Usage

Run the application and follow the interactive menu prompts to manage your tasks.

## Architecture

The application follows a modular architecture:
- `models.py`: Task data model
- `engine.py`: Core business logic
- `interface.py`: CLI menu and user interaction
- `main.py`: Application entry point