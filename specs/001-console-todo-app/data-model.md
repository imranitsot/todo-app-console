# Data Model: In-Memory Console Todo Application

**Feature**: 001-console-todo-app
**Date**: 2026-01-01
**Status**: Complete

## Overview

This document defines the domain model for the todo application. The model is storage-agnostic and will work identically in Phase I (in-memory) and Phase II (database-backed).

---

## Entity: Todo

Represents a single task to be tracked.

### Attributes

| Field | Type | Required | Default | Description | Validation Rules |
|-------|------|----------|---------|-------------|------------------|
| `id` | `int` | Yes | Auto-generated | Unique identifier | Must be positive integer ≥ 1 |
| `title` | `str` | Yes | None | Task name | Must be non-empty after stripping whitespace |
| `description` | `str` | No | `""` (empty string) | Additional task details | Can be empty or any string |
| `completed` | `bool` | No | `False` | Completion status | Must be `True` or `False` |

### Constraints

1. **Unique ID**: Each todo must have a unique ID within the session
2. **Sequential IDs**: IDs are assigned sequentially starting from 1
3. **Non-reusable IDs**: IDs are never reused, even after deletion
4. **Required Title**: Title cannot be empty or whitespace-only
5. **Immutable ID**: Once assigned, a todo's ID never changes

### State Transitions

```
[New Todo]
    ↓
id: auto-generated (1, 2, 3, ...)
title: user-provided (validated)
description: user-provided or ""
completed: False
    ↓
[Active Todo] ────────────────┐
    ↓                         │
    │                         │
    ↓                         │
completed = True              │ (update title/description)
    ↓                         │
[Completed Todo] ←────────────┘
    ↓
(deleted)
    ↓
[Removed from storage]
(ID not reused)
```

### Business Rules

1. **Creation**:
   - Title must be provided and non-empty
   - Description is optional (defaults to empty string)
   - ID is auto-generated sequentially
   - New todos are always incomplete (`completed = False`)

2. **Update**:
   - Can update title (must remain non-empty)
   - Can update description (can be empty)
   - Cannot update ID
   - Cannot update completion status via update command (use complete command)

3. **Completion**:
   - Can mark incomplete todo as complete
   - Marking already-complete todo as complete is allowed (idempotent)
   - Cannot mark todo as incomplete once completed (no "uncomplete" operation in Phase I)

4. **Deletion**:
   - Can delete any todo (complete or incomplete)
   - Deleted todo IDs are never reused
   - Deletion is permanent (no soft delete, no undo in Phase I)

---

## Python Implementation

### Phase I: Dataclass

```python
from dataclasses import dataclass

@dataclass
class Todo:
    """
    Represents a todo item.

    Attributes:
        id: Unique sequential integer identifier (≥ 1)
        title: Non-empty task name
        description: Optional task details (default: empty string)
        completed: Completion status (default: False)
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False

    def __post_init__(self):
        """Validate todo data after initialization."""
        if self.id < 1:
            raise ValueError("Todo ID must be positive integer ≥ 1")
        if not self.title or not self.title.strip():
            raise ValueError("Todo title cannot be empty")
        # Strip whitespace from title
        self.title = self.title.strip()
```

### Phase II: SQLModel (Future)

```python
# Future Phase II implementation (for reference)
from sqlmodel import Field, SQLModel

class Todo(SQLModel, table=True):
    """Todo model for database persistence."""
    id: int = Field(primary_key=True)
    title: str = Field(index=True)
    description: str = Field(default="")
    completed: bool = Field(default=False)
```

**Migration Note**: The dataclass structure maps directly to SQLModel. Only the class definition changes; business logic remains identical.

---

## Data Examples

### Valid Todos

```python
# Minimal todo (title only)
Todo(id=1, title="Buy groceries", description="", completed=False)

# Todo with description
Todo(id=2, title="Finish report", description="Complete quarterly sales analysis", completed=False)

# Completed todo
Todo(id=3, title="Call dentist", description="", completed=True)

# Todo with long description
Todo(
    id=4,
    title="Review pull request",
    description="Check code quality, test coverage, and documentation for PR #123",
    completed=False
)
```

### Invalid Todos

```python
# Invalid: ID less than 1
Todo(id=0, title="Invalid", description="", completed=False)
# Raises: ValueError("Todo ID must be positive integer ≥ 1")

# Invalid: Empty title
Todo(id=1, title="", description="Some description", completed=False)
# Raises: ValueError("Todo title cannot be empty")

# Invalid: Whitespace-only title
Todo(id=1, title="   ", description="", completed=False)
# Raises: ValueError("Todo title cannot be empty")
```

---

## Storage Structure

### Phase I: In-Memory (Dictionary)

```python
# TodoService internal storage
class TodoService:
    def __init__(self):
        self._todos: dict[int, Todo] = {}
        self._next_id: int = 1

    def add_todo(self, title: str, description: str = "") -> tuple[bool, str, Todo | None]:
        """Add new todo to in-memory storage."""
        todo = Todo(
            id=self._next_id,
            title=title,
            description=description,
            completed=False
        )
        self._todos[self._next_id] = todo
        self._next_id += 1
        return (True, f"Todo added successfully with ID {todo.id}", todo)

    def get_all_todos(self) -> list[Todo]:
        """Return all todos as a list."""
        return list(self._todos.values())

    def get_todo(self, todo_id: int) -> Todo | None:
        """Get todo by ID."""
        return self._todos.get(todo_id)
```

### Phase II: Database (Future)

```python
# Future Phase II - service layer remains similar
def add_todo(self, title: str, description: str = "") -> tuple[bool, str, Todo | None]:
    """Add new todo to database."""
    todo = Todo(title=title, description=description, completed=False)
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return (True, f"Todo added successfully with ID {todo.id}", todo)
```

**Migration Note**: Service method signatures remain identical. Only storage mechanism changes.

---

## Validation Rules Summary

| Rule | Check | Error Message |
|------|-------|---------------|
| ID positive | `id >= 1` | "Todo ID must be positive integer ≥ 1" |
| Title non-empty | `title and title.strip()` | "Todo title cannot be empty" |
| Description type | `isinstance(description, str)` | "Description must be a string" |
| Completed type | `isinstance(completed, bool)` | "Completed must be boolean" |

---

## Relationships

Phase I has no relationships (single entity application).

Phase II may add:
- **User** → **Todo** (one-to-many): A user owns many todos
- **Todo** → **Tag** (many-to-many): A todo can have multiple tags
- **Todo** → **Category** (many-to-one): A todo belongs to one category

These relationships are out of scope for Phase I.

---

## Index Strategy

### Phase I: In-Memory

No indexes needed. Dictionary provides O(1) lookup by ID.

### Phase II: Database (Future)

Recommended indexes:
- Primary key on `id` (automatic)
- Index on `title` for search functionality
- Index on `completed` for filtering

---

## Data Lifecycle

```
┌─────────────┐
│   CREATE    │  User adds todo via "add" command
│  (add_todo) │  → ID assigned, stored in dict
└──────┬──────┘
       │
       ↓
┌─────────────┐
│    READ     │  User views todos via "list" command
│ (get_todos) │  → Convert dict values to list
└──────┬──────┘
       │
       ↓
┌─────────────┐
│   UPDATE    │  User updates via "update" command
│(update_todo)│  → Find by ID, modify fields, save
└──────┬──────┘
       │
       ↓
┌─────────────┐
│  COMPLETE   │  User completes via "complete" command
│(complete_   │  → Set completed = True
│    todo)    │
└──────┬──────┘
       │
       ↓
┌─────────────┐
│   DELETE    │  User deletes via "delete" command
│(delete_todo)│  → Remove from dict (ID not reused)
└─────────────┘
```

---

## Performance Considerations

### Phase I Targets (from spec)

- **Capacity**: Handle 1000+ todos
- **List operation**: Complete in <2 seconds
- **Add/Update/Delete**: Complete in <5 seconds

### Analysis

- **Dictionary storage**: O(1) lookup, O(1) insert, O(1) delete
- **List all todos**: O(n) where n = number of todos
- **Expected n**: 1000 todos (per spec)
- **List conversion**: `list(dict.values())` is very fast for n=1000
- **Conclusion**: Performance targets easily met with dict storage

### Phase II Considerations

Database queries will be slower than in-memory dict. Use indexes and query optimization to maintain performance.

---

## Summary

The Todo domain model is:
- ✅ Simple: 4 attributes, clear validation rules
- ✅ Storage-agnostic: Works with dict or database
- ✅ Spec-compliant: Matches all FR requirements
- ✅ Forward-compatible: Maps cleanly to SQLModel
- ✅ Testable: Clear validation rules and business logic
- ✅ Performant: Meets all performance targets
