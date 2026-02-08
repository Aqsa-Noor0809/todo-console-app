"""
This module provides the command-line interface for the Todo App.
"""

import sys

from todo.models import Todo
from todo.service import TodoService

def _display_todo(todo: Todo):
    """
    Prints a single Todo item to the console in a user-friendly format.
    """
    print(str(todo))

def _display_todos(todos: list[Todo]):
    """
    Prints a list of Todo items to the console.
    """
    if not todos:
        print("No todo items found.")
        return
    for todo in todos:
        _display_todo(todo)

def main():
    """
    The entry point of the interactive CLI application.
    """
    service = TodoService()

    while True:
        print("\n--- Todo App Menu ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete")
        print("6. Exit")
        print("---------------------")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == '1':
                description = input("Enter task description: ").strip()
                if description:
                    todo = service.add_todo(description)
                    print(f"Added todo: '{todo.description}' with ID {todo.id}")
                else:
                    print("Description cannot be empty.")
            elif choice == '2':
                todos = service.get_all_todos()
                _display_todos(todos)
            elif choice == '3':
                todo_id_str = input("Enter the ID of the task to update: ").strip()
                new_description = input("Enter the new description: ").strip()
                if not new_description:
                    print("New description cannot be empty.")
                    continue
                todo_id = int(todo_id_str)
                todo = service.update_todo(todo_id, new_description)
                print(f"Updated todo: '{todo.description}' (ID: {todo.id})")
            elif choice == '4':
                todo_id_str = input("Enter the ID of the task to delete: ").strip()
                todo_id = int(todo_id_str)
                service.delete_todo(todo_id)
                print(f"Deleted todo with ID: {todo_id}")
            elif choice == '5':
                todo_id_str = input("Enter the ID of the task to mark complete: ").strip()
                todo_id = int(todo_id_str)
                todo = service.mark_todo_completed(todo_id)
                print(f"Completed todo: '{todo.description}' (ID: {todo.id})")
            elif choice == '6':
                print("Exiting Todo App. Goodbye!")
                sys.exit(0)
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")
        except ValueError as e:
            print(f"Error: Invalid input. {e}", file=sys.stderr)
        except KeyError as e:
            print(f"Error: {e}", file=sys.stderr)
        except Exception as e:
            print(f"An unexpected error occurred: {e}", file=sys.stderr)

if __name__ == "__main__":
    main()
