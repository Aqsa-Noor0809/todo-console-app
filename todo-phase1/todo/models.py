"""
This module defines the Todo model for the Todo App.
"""

class Todo:
    """
    Represents a single todo item.
    """
    MAX_DESCRIPTION_LENGTH = 200

    def __init__(self, description: str, id: int = None, completed: bool = False):
        if not description or description.isspace():
            raise ValueError("Description cannot be empty.")
        if len(description) > self.MAX_DESCRIPTION_LENGTH:
            raise ValueError(f"Description cannot exceed {self.MAX_DESCRIPTION_LENGTH} characters.")
        
        if id is not None and (not isinstance(id, int) or id <= 0):
            raise ValueError("ID must be a positive integer.")

        self._id = id
        self._description = description
        self._completed = completed

    @property
    def id(self) -> int:
        return self._id

    @property
    def description(self) -> str:
        return self._description

    @property
    def completed(self) -> bool:
        return self._completed

    def mark_completed(self):
        """
        Marks the todo item as completed.
        """
        self._completed = True

    def mark_incomplete(self):
        """
        Marks the todo item as incomplete.
        """
        self._completed = False

    def __str__(self) -> str:
        """
        Returns a string representation of the Todo item.
        """
        status = "x" if self._completed else " "
        return f"[{status}] {self._id}: {self._description}"

    def __repr__(self) -> str:
        """
        Returns an unambiguous string representation of the Todo object, primarily for debugging.
        """
        return (f"Todo(id={self._id}, description='{self._description}', "
                f"completed={self._completed})")

    def __eq__(self, other):
        if not isinstance(other, Todo):
            return NotImplemented
        return self.id == other.id and \
               self.description == other.description and \
               self.completed == other.completed
