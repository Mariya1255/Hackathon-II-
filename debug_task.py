#!/usr/bin/env python3
"""
Simple test to check the Task class structure
"""
import sys
import os

# Add the current directory to the path
sys.path.insert(0, os.path.abspath('.'))

# Import the module
from src.models import Task

print("Task class attributes:")
print(f"  __annotations__: {getattr(Task, '__annotations__', 'NOT FOUND')}")
print(f"  __dataclass_fields__: {getattr(Task, '__dataclass_fields__', 'NOT FOUND')}")

# Check the actual source
import inspect
source = inspect.getsource(Task)
print(f"Task class source preview:")
print(source[:500] + "..." if len(source) > 500 else source)

# Try creating an instance
try:
    task = Task(1, "Test Title", "Test Description", "pending")
    print(f"Task created successfully: id={task.id}, title={task.title}, description={task.description}, status={task.status}")
except Exception as e:
    print(f"Error creating task: {e}")

    # Try with different parameter combinations
    try:
        task = Task(1, "Test Title")
        print(f"Task with 2 params: id={task.id}, title={task.title}")
    except Exception as e2:
        print(f"Error with 2 params: {e2}")

    try:
        task = Task(1, "Test Title", "Test Description")
        print(f"Task with 3 params: id={task.id}, title={task.title}, description={task.description}")
    except Exception as e3:
        print(f"Error with 3 params: {e3}")