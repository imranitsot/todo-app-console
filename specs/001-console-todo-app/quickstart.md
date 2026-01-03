# Quickstart Guide: Console Todo Application

**Version**: Phase I (In-Memory)
**Date**: 2026-01-01

## What is this?

A simple command-line todo application that helps you track tasks. All data is stored in memory and lost when you exit (by design).

---

## Prerequisites

- Python 3.13 or higher installed
- Command line / terminal access
- No additional libraries needed (uses Python standard library only)

---

## Installation

1. Clone or download the repository
2. Navigate to the project directory:
   ```bash
   cd todo-app
   ```
3. No dependencies to install!

---

## Running the Application

### Start the app:

```bash
python src/main.py
```

### You'll see:

```
=================================
  Console Todo Application
=================================
Type 'help' for available commands

>
```

---

## Basic Usage

### 1. Add your first todo

```
> add "Buy groceries"
Todo added successfully with ID 1
```

### 2. View your todos

```
> list
Todos:
  [1] Buy groceries [Incomplete]
```

### 3. Add more todos

```
> add "Finish report" "Complete quarterly sales analysis"
Todo added successfully with ID 2

> add "Call dentist"
Todo added successfully with ID 3
```

### 4. Mark a todo complete

```
> complete 1
Todo 1 marked as complete

> list
Todos:
  [1] Buy groceries [Complete]
  [2] Finish report [Incomplete]
      Description: Complete quarterly sales analysis
  [3] Call dentist [Incomplete]
```

### 5. Update a todo

```
> update 3 "Call dentist to schedule cleaning"
Todo 3 updated successfully
```

### 6. Delete a todo

```
> delete 2
Todo 2 deleted successfully

> list
Todos:
  [1] Buy groceries [Complete]
  [3] Call dentist to schedule cleaning [Incomplete]
```

### 7. Get help

```
> help
Available Commands:

  add <title> [description]
      Create a new todo
      Example: add "Buy groceries"
      ...
```

### 8. Exit the application

```
> exit
Goodbye! All todos have been cleared from memory.
```

---

## All Commands

| Command | What it does | Example |
|---------|--------------|---------|
| `add <title> [description]` | Create new todo | `add "Buy milk"` |
| `list` | View all todos | `list` |
| `update <id> <title> [description]` | Modify a todo | `update 1 "New title"` |
| `delete <id>` | Remove a todo | `delete 1` |
| `complete <id>` | Mark todo as done | `complete 1` |
| `help` | Show command list | `help` |
| `exit` | Quit the app | `exit` |

---

## Tips & Tricks

### Use quotes for multi-word titles

```
> add Buy milk and eggs
Error: Title is required
(interpreted as command "add" with just "Buy")

> add "Buy milk and eggs"
Todo added successfully with ID 1
✓ Correct!
```

### Commands are case-insensitive

All of these work:
```
> add "Task"
> ADD "Task"
> Add "Task"
```

### Descriptions are optional

```
> add "Simple task"
Todo added successfully with ID 1

> add "Complex task" "This is the description"
Todo added successfully with ID 2
```

### IDs don't change

Even if you delete todos, IDs stay the same:

```
> add "Task 1"
Todo added successfully with ID 1

> add "Task 2"
Todo added successfully with ID 2

> delete 1

> add "Task 3"
Todo added successfully with ID 3
(ID 1 is not reused)
```

---

## Common Issues

### "Error: Invalid ID format"

❌ Problem:
```
> complete abc
Error: Invalid ID format. Please provide a number
```

✓ Solution: Use the numeric ID shown in `list` command

---

### "Error: Todo with ID X not found"

❌ Problem:
```
> delete 999
Error: Todo with ID 999 not found
```

✓ Solution: Run `list` to see available IDs, then use one that exists

---

### "Error: Title cannot be empty"

❌ Problem:
```
> add ""
Error: Title cannot be empty
```

✓ Solution: Provide a non-empty title

---

### Empty input does nothing

```
>
>
```

This is normal - just press Enter again to continue

---

## Limitations (Phase I)

This Phase I version intentionally does **NOT** include:

- ❌ Saving todos to file (data lost on exit)
- ❌ Searching or filtering todos
- ❌ Due dates or reminders
- ❌ Categories or tags
- ❌ Undo/redo
- ❌ Multi-user support

These features may be added in future phases.

---

## Example Session

Here's a complete workflow:

```
$ python src/main.py

=================================
  Console Todo Application
=================================
Type 'help' for available commands

> add "Buy groceries"
Todo added successfully with ID 1

> add "Finish report" "Q4 sales analysis due Friday"
Todo added successfully with ID 2

> add "Call dentist"
Todo added successfully with ID 3

> list
Todos:
  [1] Buy groceries [Incomplete]
  [2] Finish report [Incomplete]
      Description: Q4 sales analysis due Friday
  [3] Call dentist [Incomplete]

> complete 1
Todo 1 marked as complete

> complete 3
Todo 3 marked as complete

> list
Todos:
  [1] Buy groceries [Complete]
  [2] Finish report [Incomplete]
      Description: Q4 sales analysis due Friday
  [3] Call dentist [Complete]

> update 2 "Finish report" "Q4 sales analysis - extended to Monday"
Todo 2 updated successfully

> delete 3
Todo 3 deleted successfully

> list
Todos:
  [1] Buy groceries [Complete]
  [2] Finish report [Incomplete]
      Description: Q4 sales analysis - extended to Monday

> exit
Goodbye! All todos have been cleared from memory.
```

---

## Troubleshooting

### Application won't start

Check Python version:
```bash
python --version
# Should be 3.13 or higher
```

If using older Python, upgrade or use:
```bash
python3.13 src/main.py
```

### "Module not found" error

Make sure you're in the project root directory:
```bash
pwd  # Should show .../todo-app
ls   # Should show src/ directory
```

### Commands not working

1. Type `help` to see correct syntax
2. Ensure quotes around multi-word arguments
3. Check IDs with `list` command before update/delete/complete
4. Commands are case-insensitive, but spelling must be correct

---

## Getting Help

- Type `help` in the application for command reference
- Read the error messages - they tell you what went wrong
- Check this quickstart guide for examples
- Review `/specs/001-console-todo-app/contracts/commands.md` for complete command specifications

---

## What's Next?

After using Phase I, future phases will add:

- **Phase II**: Save todos to database (persistent storage)
- **Phase III**: Natural language interface (AI-powered)
- **Phase IV**: Web interface (browser-based)
- **Phase V**: Multi-user support and authentication

Each phase builds on Phase I's solid foundation.

---

## Summary

You now know how to:
- ✅ Start the application
- ✅ Add, view, update, delete, and complete todos
- ✅ Use all 7 commands
- ✅ Handle common errors
- ✅ Navigate a typical session

**Ready to get started?**

```bash
python src/main.py
```

Happy task tracking! 📝
