"""Console output formatting"""
from src.models.todo import Todo


def format_todo_list(todos: list[Todo]) -> str:
    """
    Format a list of todos for console display.

    Args:
        todos: List of Todo objects to format

    Returns:
        Formatted string with all todos
    """
    if not todos:
        return format_empty_list()

    lines = ["Todos:"]
    for todo in todos:
        status = "Complete" if todo.completed else "Incomplete"
        lines.append(f"  [{todo.id}] {todo.title} [{status}]")
        if todo.description:
            lines.append(f"      Description: {todo.description}")
    return "\n".join(lines)


def format_empty_list() -> str:
    """Format message for empty todo list"""
    return 'No todos found. Use \'add "<title>"\' to create one.'


def format_error(message: str) -> str:
    """
    Format an error message.

    Args:
        message: Error message text

    Returns:
        Formatted error message
    """
    if message.startswith("Error:"):
        return message
    return f"Error: {message}"


def format_success(message: str) -> str:
    """
    Format a success message for add command.

    Args:
        message: Success message text

    Returns:
        Formatted success message
    """
    return message


def format_help() -> str:
    """Format help message with all available commands"""
    return """Available Commands:

  add <title> [description]
      Create a new todo
      Example: add "Buy groceries"
      Example: add "Finish report" "Complete quarterly analysis"

  list
      View all todos
      Example: list

  update <id> <title> [description]
      Update an existing todo
      Example: update 1 "New title"
      Example: update 2 "New title" "New description"

  delete <id>
      Delete a todo
      Example: delete 1

  complete <id>
      Mark a todo as complete
      Example: complete 1

  help
      Show this help message

  exit
      Exit the application

Note: Commands are case-insensitive (add, ADD, Add all work)"""


def format_goodbye() -> str:
    """Format goodbye message for exit command"""
    return "Goodbye! All todos have been cleared from memory."


def format_complete_success(todo_id: int) -> str:
    """Format success message for complete command"""
    return f"Todo {todo_id} marked as complete"


def format_update_success(todo_id: int) -> str:
    """Format success message for update command"""
    return f"Todo {todo_id} updated successfully"


def format_delete_success(todo_id: int) -> str:
    """Format success message for delete command"""
    return f"Todo {todo_id} deleted successfully"
