"""Command parsing and validation"""
import shlex


def parse_command(input_str: str) -> dict:
    """
    Parse user input into a structured command.

    Args:
        input_str: Raw user input string

    Returns:
        Dictionary with:
        - command: The command name (lowercase)
        - args: List of command arguments
        - error: Error message if parsing failed, None otherwise
    """
    # Handle empty input
    if not input_str or not input_str.strip():
        return {"command": None, "args": [], "error": None}

    try:
        # Use shlex to properly handle quoted strings
        parts = shlex.split(input_str)
        if not parts:
            return {"command": None, "args": [], "error": None}

        # Extract command (case-insensitive) and arguments
        command = parts[0].lower()
        args = parts[1:]

        return {"command": command, "args": args, "error": None}
    except ValueError as e:
        return {"command": None, "args": [], "error": f"Error: Invalid command format: {str(e)}"}
