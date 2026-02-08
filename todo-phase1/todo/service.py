"""
This module defines the TodoService for managing Todo items.
"""

from todo.models import Todo

class TodoService:
    """
    Manages a collection of Todo items.
    """
    def __init__(self):
        self._todos: list[Todo] = []
        self._next_id = 1

    def add_todo(self, description: str) -> Todo:
        """
        Creates and adds a new Todo item to the service.
        """
        todo = Todo(description=description, id=self._next_id)
        self._next_id += 1
        self._todos.append(todo)
        return todo

    def get_all_todos(self) -> list[Todo]:
        """
        Retrieves all todo items currently managed by the service.
        Returns a copy to prevent external modification.
        """
        return list(self._todos)

    def get_todo_by_id(self, todo_id: int) -> Todo:
        """
        Retrieves a specific Todo item by its ID.
        """
        if not isinstance(todo_id, int) or todo_id <= 0:
            raise ValueError("Todo ID must be a positive integer.")
        
        for todo in self._todos:
            if todo.id == todo_id:
                return todo
        raise KeyError(f"Todo with ID {todo_id} not found.")

    def mark_todo_completed(self, todo_id: int) -> Todo:
        """
        Marks a specific todo item as completed.
        """
        todo = self.get_todo_by_id(todo_id)
        todo.mark_completed()
        return todo

    def mark_todo_incomplete(self, todo_id: int) -> Todo:
        """
        Marks a specific todo item as incomplete.
        """
        todo = self.get_todo_by_id(todo_id)
        todo.mark_incomplete()
        return todo

    def delete_todo(self, todo_id: int) -> None:
        """
        Deletes a specific todo item from the service.
        """
        if not isinstance(todo_id, int) or todo_id <= 0:
            raise ValueError("Todo ID must be a positive integer.")
            
        initial_len = len(self._todos)
        self._todos = [todo for todo in self._todos if todo.id != todo_id]
        if len(self._todos) == initial_len:
            raise KeyError(f"Todo with ID {todo_id} not found.")

    def update_todo(self, todo_id: int, new_description: str) -> Todo:
        """
        Updates the description of an existing todo item.
        """
        if not isinstance(todo_id, int) or todo_id <= 0:
            raise ValueError("Todo ID must be a positive integer.")
        if not new_description or new_description.isspace():
            raise ValueError("Description cannot be empty.")

        for i, todo in enumerate(self._todos):
            if todo.id == todo_id:
                # Create a new Todo object with the updated description
                # and retain the original ID and completed status
                updated_todo = Todo(
                    description=new_description,
                    id=todo.id,
                    completed=todo.completed
                )
                self._todos[i] = updated_todo
                return updated_todo
        raise KeyError(f"Todo with ID {todo_id} not found.")
