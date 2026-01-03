# Console Todo Application

A simple command-line todo application that runs entirely in memory. Perfect for tracking tasks during a terminal session.

## Features

- ✅ Add todos with title and optional description
- ✅ View all todos with IDs and completion status
- ✅ Mark todos as complete
- ✅ Update todo title and description
- ✅ Delete todos
- ✅ Built-in help command
- ✅ Graceful exit

## Prerequisites

- Python 3.13 or higher
- No external dependencies (uses Python standard library only)

## Installation

1. Clone this repository:
   ```bash
   git clone <repository-url>
   cd todo-app
   ```

2. No additional installation required!

## Usage

### Start the application

```bash
python -m src.main
```

Or alternatively:
```bash
python src/main.py
```

### Available Commands

| Command | Description | Example |
|---------|-------------|---------|
| `add "<title>" ["<description>"]` | Create a new todo | `add "Buy groceries"` |
| `list` | View all todos | `list` |
| `complete <id>` | Mark todo as complete | `complete 1` |
| `update <id> "<title>" ["<description>"]` | Update a todo | `update 1 "New title"` |
| `delete <id>` | Delete a todo | `delete 1` |
| `help` | Show all commands | `help` |
| `exit` | Quit the application | `exit` |

### Example Session

```
$ python -m src.main

=================================
  Console Todo Application
=================================
Type 'help' for available commands

> add "Buy groceries"
Todo added successfully with ID 1

> add "Finish report" "Complete quarterly sales analysis"
Todo added successfully with ID 2

> list
Todos:
  [1] Buy groceries [Incomplete]
  [2] Finish report [Incomplete]
      Description: Complete quarterly sales analysis

> complete 1
Todo 1 marked as complete

> list
Todos:
  [1] Buy groceries [Complete]
  [2] Finish report [Incomplete]
      Description: Complete quarterly sales analysis

> exit
Goodbye! All todos have been cleared from memory.
```

## Important Notes

- **In-Memory Only**: All todos are stored in memory and will be lost when you exit the application (by design for Phase I)
- **Single Session**: Data persists only during the current application run
- **Single User**: Designed for single-user terminal usage

## Project Structure

```
todo-app/
├── src/
│   ├── __init__.py
│   ├── main.py              # Application entry point
│   ├── models/
│   │   ├── __init__.py
│   │   └── todo.py          # Todo domain model
│   ├── services/
│   │   ├── __init__.py
│   │   └── todo_service.py  # Business logic
│   └── cli/
│       ├── __init__.py
│       ├── parser.py         # Command parsing
│       └── formatter.py      # Output formatting
├── tests/
│   └── __init__.py
└── README.md
```

## Development

This is Phase I of a multi-phase project:

- **Phase I** (Current): In-memory console application
- **Phase II** (Future): FastAPI backend with database persistence
- **Phase III** (Future): AI-powered conversational interface
- **Phase IV-V** (Future): Web interface and multi-user support

## License

This project is part of a learning exercise following spec-driven development principles.
