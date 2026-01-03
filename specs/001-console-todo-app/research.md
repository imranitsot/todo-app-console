# Research & Architecture Decisions

**Feature**: In-Memory Console Todo Application
**Date**: 2026-01-01
**Status**: Complete

## Overview

This document captures architectural decisions for Phase I implementation based on constitutional principles, specification requirements, and Python standard practices. All decisions prioritize simplicity, forward compatibility, and adherence to Phase I constraints.

---

## Decision 1: Command Parsing Strategy

**Question**: How to parse user input into structured commands with arguments?

**Decision**: String splitting with case-insensitive command matching

**Rationale**:
- Simplest approach that meets all requirements
- Python's `str.split()` and `str.lower()` are sufficient
- Supports both single-word commands (`list`, `help`, `exit`) and commands with arguments (`add "Title"`, `complete 1`)
- No need for complex parsing libraries (argparse, click) for this simple command set

**Implementation Approach**:
```
1. Read raw input string from user
2. Convert command name to lowercase for case-insensitivity
3. Split input to extract command and arguments
4. Match command to handler function
5. Pass arguments to handler
```

**Alternatives Considered**:
- **argparse**: Too complex for simple command set; violates simplicity principle
- **Regular expressions**: Unnecessary complexity; split() is sufficient
- **Command object pattern**: Over-abstraction for 7 commands; violates simplicity principle

**Forward Compatibility**: Command parsing can be replaced with API route handlers in Phase II. The command-to-action mapping structure remains the same.

---

## Decision 2: ID Generation

**Question**: How to generate and manage sequential todo IDs?

**Decision**: Counter variable starting at 1, incremented on each add

**Rationale**:
- Simple integer counter meets "sequential ID starting from 1" requirement
- No need for UUID or complex ID generation
- IDs never reused even after deletion (per spec requirement)
- Easy to implement and understand

**Implementation Approach**:
```python
# In TodoService class:
self._next_id = 1
self._todos = {}  # dict mapping ID -> Todo

def add_todo(title, description):
    todo_id = self._next_id
    todo = Todo(id=todo_id, title=title, description=description)
    self._todos[todo_id] = todo
    self._next_id += 1
    return todo
```

**Alternatives Considered**:
- **UUID**: Unnecessary complexity; sequential integers are simpler and meet requirements
- **List index**: Would require renumbering after deletion; violates spec requirement
- **Timestamp-based**: Non-sequential; violates spec requirement

**Forward Compatibility**: In Phase II, this becomes a database auto-increment column. The domain logic remains unchanged.

---

## Decision 3: Data Storage Structure

**Question**: List vs dict for in-memory todo storage?

**Decision**: Dictionary mapping ID → Todo object

**Rationale**:
- O(1) lookup by ID for update/delete/complete operations
- No need to search through list to find todo by ID
- Supports sparse IDs (gaps from deletion) naturally
- Simpler than maintaining both a list and ID-to-index mapping

**Implementation Approach**:
```python
self._todos: dict[int, Todo] = {}

# Fast operations:
todo = self._todos.get(todo_id)  # O(1) lookup
self._todos[todo_id] = updated_todo  # O(1) update
del self._todos[todo_id]  # O(1) delete

# List view:
list(self._todos.values())  # Convert to list for display
```

**Alternatives Considered**:
- **List**: O(n) lookup for updates/deletes; less efficient
- **List + dict hybrid**: Unnecessary complexity for Phase I scale

**Forward Compatibility**: Dictionary structure mirrors database table access pattern. In Phase II, `self._todos` becomes a database query.

---

## Decision 4: Error Handling Pattern

**Question**: Return values vs exceptions for validation errors?

**Decision**: Return `(success: bool, message: str)` tuples from service layer

**Rationale**:
- Errors are expected conditions, not exceptional situations
- Caller (CLI layer) needs both success status and user-friendly message
- No stack traces leaked to user
- Simple to handle in command loop
- Aligns with "graceful error handling" principle

**Implementation Approach**:
```python
# Service layer returns:
(True, "Todo added successfully with ID 1")
(False, "Todo with ID 999 not found")

# CLI layer handles:
success, message = service.add_todo(title, description)
print(message)
```

**Alternatives Considered**:
- **Exceptions for validation errors**: Validation errors are expected, not exceptional; exceptions add complexity
- **Custom Result class**: Over-engineering for simple success/error cases
- **None for errors**: Loses error message information

**Forward Compatibility**: In Phase II, these become HTTP status codes and JSON responses:
- `(True, message)` → 200 OK with `{"message": "..."}`
- `(False, message)` → 400 Bad Request with `{"error": "..."}`

---

## Decision 5: Forward Compatibility Architecture

**Question**: How to structure code for easy Phase II database migration?

**Decision**: Service layer abstraction with domain model separation

**Rationale**:
- TodoService encapsulates all data access logic
- Todo domain model independent of storage mechanism
- CLI layer depends only on service interface, not storage details
- Clean separation enables replacing in-memory storage with database without changing business logic

**Architecture Layers**:
```
┌─────────────────────────┐
│   CLI Layer             │  ← Command parsing, output formatting
│   (parser.py,           │
│    formatter.py,        │
│    main.py)             │
└─────────────────────────┘
           ↓ calls
┌─────────────────────────┐
│   Service Layer         │  ← Business logic, validation
│   (todo_service.py)     │  ← Storage abstraction point
└─────────────────────────┘
           ↓ uses
┌─────────────────────────┐
│   Domain Model          │  ← Data structure definition
│   (todo.py)             │  ← Storage-agnostic
└─────────────────────────┘
           ↓ stored in
┌─────────────────────────┐
│   In-Memory Storage     │  ← Phase I: dict
│   (dict in service)     │  ← Phase II: database
└─────────────────────────┘
```

**Phase II Migration Path**:
1. Replace `self._todos` dict with database session
2. Add SQLModel/SQLAlchemy ORM models (based on Todo dataclass)
3. Update service methods to use database queries instead of dict operations
4. CLI layer remains unchanged
5. Add FastAPI routes that call same service methods

**Implementation Constraints**:
- Service methods must not reference storage implementation (no `dict` in signatures)
- Service methods must not depend on console I/O
- Todo model must not contain persistence logic

**Alternatives Considered**:
- **Repository pattern**: Too abstract for Phase I; violates simplicity principle
- **Monolithic script**: Impossible to migrate to database without full rewrite
- **Direct dict access from CLI**: Couples CLI to storage implementation

---

## Decision 6: Module Organization

**Decision**: Layered modules by responsibility

**File Structure**:
```
src/
├── models/todo.py          # Domain model (dataclass)
├── services/todo_service.py # Business logic + in-memory storage
├── cli/parser.py           # Command parsing
├── cli/formatter.py        # Output formatting
└── main.py                 # Entry point + command loop
```

**Rationale**:
- Clear separation of concerns
- Each file has single responsibility
- Easy to locate functionality
- Supports future expansion (add more models, services, commands)

**Alternatives Considered**:
- **Single file**: Violates modularity, hard to maintain
- **More granular split**: Over-engineering for ~500 lines of code

---

## Technology Stack Summary

| Component | Technology | Justification |
|-----------|------------|---------------|
| Language | Python 3.13+ | Per spec requirement |
| Domain Model | `dataclass` | Simple, readable, built-in |
| Storage | `dict[int, Todo]` | Fast lookups, simple |
| I/O | `input()`, `print()` | Standard library, sufficient |
| Parsing | `str.split()`, `str.lower()` | Simple, meets requirements |
| Testing | Manual verification | Per spec, automated testing in Phase II |

---

## Architectural Principles Applied

### From Constitution

1. **Simplicity Over Abstraction**: No abstract base classes, no complex patterns, no frameworks
2. **In-Memory First**: Dict storage, no persistence, data lost on exit
3. **Command-Driven Interface**: Text commands, explicit parsing, deterministic behavior
4. **Graceful Error Handling**: Return tuples, no exceptions for validation, clear messages
5. **Readability for Juniors**: Standard patterns, clear names, minimal nesting
6. **Forward Compatibility**: Service layer abstraction, storage-agnostic domain model

### From Specification

- Sequential integer IDs starting from 1
- Case-insensitive commands
- Human-readable error messages
- No crashes on invalid input
- Performance: handle 1000+ todos
- Constraints: no external dependencies

---

## Risk Assessment

| Risk | Mitigation | Status |
|------|------------|--------|
| Performance degradation with 1000+ todos | Dict provides O(1) lookups; Python handles this easily | ✅ Mitigated |
| Complex command parsing errors | Keep commands simple; validate at parse time | ✅ Mitigated |
| Forward compatibility issues | Service layer abstraction, clear layer boundaries | ✅ Mitigated |
| Constitutional violations | All decisions reviewed against principles | ✅ Mitigated |

---

## Next Steps

With all architectural decisions made:
1. ✅ Phase 0 (Research) complete
2. → Phase 1: Generate data-model.md, contracts/commands.md, quickstart.md
3. → Phase 2: Generate tasks.md from design artifacts
4. → Implementation: Execute tasks according to plan
