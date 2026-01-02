#!/usr/bin/env python3
"""
Test script for the todo app.
"""
import sys
import os
# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.cli.main import TodoCLI


def test_todo_app():
    """Test the todo app functionality."""
    cli = TodoCLI()

    # Add a few todos
    print("Testing add command:")
    cli.add_todo("Buy groceries")
    cli.add_todo("Walk the dog")
    cli.add_todo("Finish report")

    print("\nTesting list command:")
    cli.list_todos()

    print("\nTesting complete command:")
    cli.complete_todo("1")

    print("\nTesting list command after completion:")
    cli.list_todos()

    print("\nTesting delete command:")
    cli.delete_todo("2")

    print("\nTesting list command after deletion:")
    cli.list_todos()

    print("\nTesting clear command:")
    cli.add_todo("Another task")
    cli.complete_todo("3")
    cli.clear_completed()

    print("\nFinal list:")
    cli.list_todos()

    print("\nTest completed successfully!")


if __name__ == "__main__":
    test_todo_app()