# Command Interface Contract

**Feature**: In-Memory Console Todo Application
**Date**: 2026-01-01
**Status**: Complete

## Overview

This document defines the complete command interface contract for the console todo application. Each command specifies its syntax, arguments, behavior, success/error responses, and examples.

---

## Command Summary

| Command | Purpose | Arguments | Example |
|---------|---------|-----------|---------|
| `add` | Create new todo | `<title> [description]` | `add "Buy groceries"` |
| `list` | View all todos | None | `list` |
| `update` | Modify existing todo | `<id> <title> [description]` | `update 1 "New title"` |
| `delete` | Remove todo | `<id>` | `delete 1` |
| `complete` | Mark todo as done | `<id>` | `complete 1` |
| `help` | Show command list | None | `help` |
| `exit` | Quit application | None | `exit` |

---

## Command Details

### 1. ADD Command

**Purpose**: Create a new todo item

**Syntax**:
```
add <title> [description]
```

**Arguments**:
- `<title>` (required): Todo title, can contain spaces if quoted
- `[description]` (optional): Todo description, can contain spaces if quoted

**Behavior**:
1. Validate title is non-empty
2. Generate next sequential ID
3. Create todo with `completed = False`
4. Store in memory
5. Return success message with assigned ID

**Success Response**:
```
Todo added successfully with ID <id>
```

**Error Responses**:
| Condition | Message |
|-----------|---------|
| Missing title | `Error: Title is required` |
| Empty title (whitespace only) | `Error: Title cannot be empty` |

**Examples**:
```
> add "Buy groceries"
Todo added successfully with ID 1

> add "Finish report" "Complete quarterly sales analysis"
Todo added successfully with ID 2

> add ""
Error: Title cannot be empty

> add
Error: Title is required
```

**Edge Cases**:
- Title with quotes: `add "Task \"quoted\" here"` → Handle escaped quotes
- Very long title (500+ chars): Accept (no hard limit in Phase I)
- Special characters in title: Accept all UTF-8 characters
- Newlines in title: Strip/replace with spaces

---

### 2. LIST Command

**Purpose**: Display all todos

**Syntax**:
```
list
```

**Arguments**: None

**Behavior**:
1. Retrieve all todos from storage
2. Sort by ID (ascending)
3. Format each todo for display
4. If empty, show friendly message

**Success Response**:
```
Todos:
  [1] Buy groceries [Incomplete]
  [2] Finish report [Complete]
      Description: Complete quarterly sales analysis
  [3] Call dentist [Incomplete]
```

**Empty State Response**:
```
No todos found. Use 'add "<title>"' to create one.
```

**Format Rules**:
- Show ID in brackets: `[1]`
- Show title
- Show completion status: `[Complete]` or `[Incomplete]`
- If description exists, show indented on next line: `      Description: <text>`
- Separate todos with blank line

**Examples**:
```
> list
Todos:
  [1] Buy groceries [Incomplete]

> list
No todos found. Use 'add "<title>"' to create one.
```

---

### 3. UPDATE Command

**Purpose**: Modify existing todo's title and/or description

**Syntax**:
```
update <id> <title> [description]
```

**Arguments**:
- `<id>` (required): Todo ID to update
- `<title>` (required): New title (or empty string "" to keep current)
- `[description]` (optional): New description (or empty string "" to keep current, or omit to keep current)

**Behavior**:
1. Validate ID is a positive integer
2. Lookup todo by ID
3. If title provided and non-empty, update title
4. If description provided, update description
5. Fields not provided remain unchanged
6. Return success message

**Success Response**:
```
Todo <id> updated successfully
```

**Error Responses**:
| Condition | Message |
|-----------|---------|
| Invalid ID format | `Error: Invalid ID format. Please provide a number` |
| Non-existent ID | `Error: Todo with ID <id> not found` |
| Missing arguments | `Error: Usage: update <id> <title> [description]` |
| Empty title | `Error: Title cannot be empty` |

**Examples**:
```
> update 1 "Buy milk and eggs"
Todo 1 updated successfully

> update 2 "Finish report" "Complete Q4 sales analysis by Friday"
Todo 2 updated successfully

> update 999 "New title"
Error: Todo with ID 999 not found

> update abc "Title"
Error: Invalid ID format. Please provide a number
```

**Edge Cases**:
- Update title only: `update 1 "New title"` → Description unchanged
- Update description only: `update 1 "" "New description"` → Title unchanged (if title="" provided)
- Note: In actual implementation, consider separate flags or syntax for partial updates

---

### 4. DELETE Command

**Purpose**: Remove a todo permanently

**Syntax**:
```
delete <id>
```

**Arguments**:
- `<id>` (required): Todo ID to delete

**Behavior**:
1. Validate ID is a positive integer
2. Lookup todo by ID
3. Remove from storage
4. ID is never reused
5. Return success message

**Success Response**:
```
Todo <id> deleted successfully
```

**Error Responses**:
| Condition | Message |
|-----------|---------|
| Invalid ID format | `Error: Invalid ID format. Please provide a number` |
| Non-existent ID | `Error: Todo with ID <id> not found` |
| Missing ID | `Error: Usage: delete <id>` |

**Examples**:
```
> delete 1
Todo 1 deleted successfully

> delete 999
Error: Todo with ID 999 not found

> delete abc
Error: Invalid ID format. Please provide a number

> delete
Error: Usage: delete <id>
```

**Edge Cases**:
- Delete completed todo: Allowed (same behavior as incomplete)
- Delete same ID twice: Second attempt returns "not found" error
- IDs not renumbered after deletion

---

### 5. COMPLETE Command

**Purpose**: Mark a todo as complete

**Syntax**:
```
complete <id>
```

**Arguments**:
- `<id>` (required): Todo ID to mark complete

**Behavior**:
1. Validate ID is a positive integer
2. Lookup todo by ID
3. Set `completed = True`
4. Return success message

**Success Response**:
```
Todo <id> marked as complete
```

**Idempotent Response** (already complete):
```
Todo <id> is already complete
```

**Error Responses**:
| Condition | Message |
|-----------|---------|
| Invalid ID format | `Error: Invalid ID format. Please provide a number` |
| Non-existent ID | `Error: Todo with ID <id> not found` |
| Missing ID | `Error: Usage: complete <id>` |

**Examples**:
```
> complete 1
Todo 1 marked as complete

> complete 1
Todo 1 is already complete

> complete 999
Error: Todo with ID 999 not found

> complete abc
Error: Invalid ID format. Please provide a number
```

**Edge Cases**:
- Completing already-complete todo: Idempotent (no error, confirmation message)
- No "uncomplete" operation in Phase I

---

### 6. HELP Command

**Purpose**: Display available commands and usage

**Syntax**:
```
help
```

**Arguments**: None

**Behavior**:
Display formatted list of all commands with examples

**Response**:
```
Available Commands:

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

Note: Commands are case-insensitive (add, ADD, Add all work)
```

**Examples**:
```
> help
<displays help text above>

> HELP
<displays help text above>
```

---

### 7. EXIT Command

**Purpose**: Quit the application gracefully

**Syntax**:
```
exit
```

**Arguments**: None

**Behavior**:
1. Display goodbye message
2. Terminate application
3. All todos lost (in-memory only)

**Response**:
```
Goodbye! All todos have been cleared from memory.
```

**Examples**:
```
> exit
Goodbye! All todos have been cleared from memory.
<application terminates>

> EXIT
Goodbye! All todos have been cleared from memory.
<application terminates>
```

---

## Universal Command Rules

### Case Sensitivity
- Commands are **case-insensitive**
- `add`, `ADD`, `Add` all work identically
- Applies to all 7 commands

### Whitespace Handling
- Leading/trailing whitespace ignored: `  add "Title"  ` → `add "Title"`
- Extra spaces between arguments collapsed: `add  "Title"` → `add "Title"`

### Invalid Commands
- Unknown command returns helpful error:
  ```
  Error: Unknown command '<command>'. Type 'help' for available commands.
  ```

### Empty Input
- Pressing Enter without typing anything:
  ```
  <returns to command prompt, no error>
  ```

### Argument Quoting
- Arguments with spaces must be quoted: `add "Buy milk and eggs"`
- Quotes can be single `'` or double `"`
- Escaped quotes inside: `add "Task with \"quotes\""`

---

## Error Response Format

All error messages follow this pattern:
```
Error: <specific error message>
```

Never show:
- Stack traces
- Internal implementation details
- Variable names or code references

---

## Command-to-Service Mapping

| Command | Service Method | Returns |
|---------|----------------|---------|
| `add` | `todo_service.add_todo(title, description)` | `(bool, str, Todo \| None)` |
| `list` | `todo_service.get_all_todos()` | `list[Todo]` |
| `update` | `todo_service.update_todo(id, title, description)` | `(bool, str)` |
| `delete` | `todo_service.delete_todo(id)` | `(bool, str)` |
| `complete` | `todo_service.complete_todo(id)` | `(bool, str)` |
| `help` | N/A (CLI layer only) | `str` |
| `exit` | N/A (CLI layer only) | N/A |

**Service Return Convention**:
- `(True, "Success message")` → Success
- `(False, "Error message")` → Error
- `(True, message, todo)` → Success with returned object

---

## Phase II Migration

In Phase II, these commands map to REST API endpoints:

| Command | HTTP Method | Endpoint | Request Body | Response |
|---------|-------------|----------|--------------|----------|
| `add` | POST | `/api/v1/todos` | `{"title": "...", "description": "..."}` | `201 Created` |
| `list` | GET | `/api/v1/todos` | None | `200 OK` |
| `update` | PUT | `/api/v1/todos/{id}` | `{"title": "...", "description": "..."}` | `200 OK` |
| `delete` | DELETE | `/api/v1/todos/{id}` | None | `204 No Content` |
| `complete` | PATCH | `/api/v1/todos/{id}/complete` | None | `200 OK` |

The service layer methods remain identical; only the interface changes from CLI to HTTP.

---

## Testing Checklist

For each command, verify:
- ✅ Valid input produces correct success response
- ✅ Invalid input produces correct error response
- ✅ Edge cases handled gracefully (empty, very long, special chars)
- ✅ Case-insensitive command matching works
- ✅ No crashes or stack traces on any input
- ✅ State changes persist within session
- ✅ Help text is accurate and complete

---

## Summary

This contract defines:
- ✅ 7 commands with complete specifications
- ✅ All success and error responses
- ✅ Argument validation rules
- ✅ Edge case handling
- ✅ Service layer mapping
- ✅ Forward compatibility with Phase II APIs

Implementation must match this contract exactly per constitutional Spec-Driven Development principle.
