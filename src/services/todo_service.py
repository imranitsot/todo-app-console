"""Todo business logic and in-memory storage"""
from src.models.todo import Todo


class TodoService:
    """Service for managing todos in memory"""

    def __init__(self):
        """Initialize the todo service with empty storage"""
        self._todos: dict[int, Todo] = {}
        self._next_id: int = 1

    def add_todo(self, title: str, description: str = "") -> tuple[bool, str, Todo | None]:
        """
        Add a new todo to storage.

        Args:
            title: Todo title (required, non-empty)
            description: Optional todo description

        Returns:
            Tuple of (success, message, todo)
            - success: True if added, False if validation failed
            - message: Success or error message
            - todo: The created Todo object if successful, None otherwise
        """
        # Validate title
        if not title or not title.strip():
            return (False, "Error: Title cannot be empty", None)

        try:
            todo = Todo(
                id=self._next_id,
                title=title,
                description=description,
                completed=False
            )
            self._todos[self._next_id] = todo
            todo_id = self._next_id
            self._next_id += 1
            return (True, f"Todo added successfully with ID {todo_id}", todo)
        except ValueError as e:
            return (False, f"Error: {str(e)}", None)

    def get_all_todos(self) -> list[Todo]:
        """
        Get all todos.

        Returns:
            List of all Todo objects, sorted by ID
        """
        return sorted(self._todos.values(), key=lambda t: t.id)

    def get_todo(self, todo_id: int) -> Todo | None:
        """
        Get a specific todo by ID.

        Args:
            todo_id: The ID of the todo to retrieve

        Returns:
            The Todo object if found, None otherwise
        """
        return self._todos.get(todo_id)

    def complete_todo(self, todo_id: int) -> tuple[bool, str]:
        """
        Mark a todo as complete.

        Args:
            todo_id: The ID of the todo to complete

        Returns:
            Tuple of (success, message)
        """
        todo = self.get_todo(todo_id)
        if not todo:
            return (False, f"Error: Todo with ID {todo_id} not found")

        if todo.completed:
            return (True, f"Todo {todo_id} is already complete")

        todo.completed = True
        return (True, f"Todo {todo_id} marked as complete")

    def update_todo(self, todo_id: int, title: str | None, description: str | None) -> tuple[bool, str]:
        """
        Update a todo's title and/or description.

        Args:
            todo_id: The ID of the todo to update
            title: New title (None to keep existing)
            description: New description (None to keep existing)

        Returns:
            Tuple of (success, message)
        """
        todo = self.get_todo(todo_id)
        if not todo:
            return (False, f"Error: Todo with ID {todo_id} not found")

        # Update title if provided and non-empty
        if title is not None and title.strip():
            todo.title = title.strip()
        elif title is not None and not title.strip():
            return (False, "Error: Title cannot be empty")

        # Update description if provided
        if description is not None:
            todo.description = description

        return (True, f"Todo {todo_id} updated successfully")

    def delete_todo(self, todo_id: int) -> tuple[bool, str]:
        """
        Delete a todo.

        Args:
            todo_id: The ID of the todo to delete

        Returns:
            Tuple of (success, message)
        """
        if todo_id not in self._todos:
            return (False, f"Error: Todo with ID {todo_id} not found")

        del self._todos[todo_id]
        # Note: _next_id is never decremented, ensuring IDs are never reused
        return (True, f"Todo {todo_id} deleted successfully")
