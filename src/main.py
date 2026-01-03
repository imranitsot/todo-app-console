"""Main application entry point"""
from src.services.todo_service import TodoService
from src.cli.parser import parse_command
from src.cli.formatter import (
    format_todo_list,
    format_error,
    format_success,
    format_help,
    format_goodbye,
    format_complete_success,
    format_update_success,
    format_delete_success
)


def main():
    """Main application loop"""
    # Initialize service
    service = TodoService()

    # Display welcome banner
    print("=" * 33)
    print("  Console Todo Application")
    print("=" * 33)
    print("Type 'help' for available commands\n")

    # Main command loop
    while True:
        try:
            # Read user input
            user_input = input("> ")

            # Parse command
            parsed = parse_command(user_input)

            # Handle parsing errors
            if parsed["error"]:
                print(parsed["error"])
                continue

            # Handle empty input
            if parsed["command"] is None:
                continue

            command = parsed["command"]
            args = parsed["args"]

            # Route command to appropriate handler
            if command == "add":
                handle_add(service, args)
            elif command == "list":
                handle_list(service)
            elif command == "complete":
                handle_complete(service, args)
            elif command == "update":
                handle_update(service, args)
            elif command == "delete":
                handle_delete(service, args)
            elif command == "help":
                print(format_help())
            elif command == "exit":
                print(format_goodbye())
                break
            else:
                print(format_error(f"Unknown command '{command}'. Type 'help' for available commands."))

        except KeyboardInterrupt:
            print("\n" + format_goodbye())
            break
        except Exception as e:
            print(format_error(f"An unexpected error occurred: {str(e)}"))


def handle_add(service: TodoService, args: list[str]):
    """Handle add command"""
    if len(args) == 0:
        print(format_error("Title is required"))
        return

    title = args[0]
    description = args[1] if len(args) > 1 else ""

    success, message, _ = service.add_todo(title, description)
    print(format_success(message) if success else message)


def handle_list(service: TodoService):
    """Handle list command"""
    todos = service.get_all_todos()
    print(format_todo_list(todos))


def handle_complete(service: TodoService, args: list[str]):
    """Handle complete command"""
    if len(args) == 0:
        print(format_error("Usage: complete <id>"))
        return

    try:
        todo_id = int(args[0])
        success, message = service.complete_todo(todo_id)
        if success:
            print(format_complete_success(todo_id))
        else:
            print(message)
    except ValueError:
        print(format_error("Invalid ID format. Please provide a number"))


def handle_update(service: TodoService, args: list[str]):
    """Handle update command"""
    if len(args) < 2:
        print(format_error("Usage: update <id> <title> [description]"))
        return

    try:
        todo_id = int(args[0])
        title = args[1]
        description = args[2] if len(args) > 2 else None

        success, message = service.update_todo(todo_id, title, description)
        if success:
            print(format_update_success(todo_id))
        else:
            print(message)
    except ValueError:
        print(format_error("Invalid ID format. Please provide a number"))


def handle_delete(service: TodoService, args: list[str]):
    """Handle delete command"""
    if len(args) == 0:
        print(format_error("Usage: delete <id>"))
        return

    try:
        todo_id = int(args[0])
        success, message = service.delete_todo(todo_id)
        if success:
            print(format_delete_success(todo_id))
        else:
            print(message)
    except ValueError:
        print(format_error("Invalid ID format. Please provide a number"))


if __name__ == "__main__":
    main()
