---
description: "Task list for In-Memory Console Todo Application implementation"
---

# Tasks: In-Memory Console Todo Application

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md (complete), spec.md (complete), research.md (complete), data-model.md (complete), contracts/commands.md (complete)

**Tests**: Manual verification only (automated testing deferred to Phase II per specification)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths reference single project structure per plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create src/ directory structure with subdirectories: models/, services/, cli/
- [X] T002 [P] Create __init__.py files in src/, src/models/, src/services/, and src/cli/
- [X] T003 [P] Create tests/ directory with __init__.py
- [X] T004 [P] Create README.md with project description and usage instructions per quickstart.md

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T005 Create Todo domain model as dataclass in src/models/todo.py with attributes: id (int), title (str), description (str, default ""), completed (bool, default False)
- [X] T006 Add validation to Todo model: ID must be ≥1, title must be non-empty after strip()
- [X] T007 Create TodoService class in src/services/todo_service.py with __init__ method initializing _todos dict and _next_id counter
- [X] T008 Implement TodoService.add_todo(title, description) method returning (success: bool, message: str, todo: Todo | None)
- [X] T009 Implement TodoService.get_all_todos() method returning list[Todo]
- [X] T010 Implement TodoService.get_todo(todo_id) method returning Todo | None
- [X] T011 Create command parser skeleton in src/cli/parser.py with parse_command(input_str) function
- [X] T012 Create output formatter skeleton in src/cli/formatter.py with format_todo_list(todos) function

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Todos (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todos and view the complete todo list

**Independent Test**: Launch application, add multiple todos with titles and descriptions, view list to confirm all appear with correct IDs and status

### Implementation for User Story 1

- [X] T013 [US1] Implement parse_command for "add" command in src/cli/parser.py: extract title and optional description from input
- [X] T014 [US1] Implement parse_command for "list" command in src/cli/parser.py: return command type with no arguments
- [X] T015 [US1] Implement format_todo_list function in src/cli/formatter.py: display todos with format "[ID] Title [Status]" and description if present
- [X] T016 [US1] Implement format_empty_list function in src/cli/formatter.py: return message "No todos found. Use 'add \"<title>\"' to create one."
- [X] T017 [US1] Implement format_success function in src/cli/formatter.py for add command: return "Todo added successfully with ID {id}"
- [X] T018 [US1] Create main application loop in src/main.py: display welcome banner, continuously read input, parse commands, execute, display results
- [X] T019 [US1] Integrate add command handler in src/main.py: call TodoService.add_todo, display formatted success/error message
- [X] T020 [US1] Integrate list command handler in src/main.py: call TodoService.get_all_todos, display formatted list or empty message

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently (MVP complete!)

---

## Phase 4: User Story 5 - Access Help and Exit Application (Priority: P1)

**Goal**: Provide help documentation and graceful application exit

**Independent Test**: Run help command to see all available commands; run exit command to cleanly terminate

### Implementation for User Story 5

- [X] T021 [US5] Implement parse_command for "help" command in src/cli/parser.py: return help command type
- [X] T022 [US5] Implement parse_command for "exit" command in src/cli/parser.py: return exit command type
- [X] T023 [US5] Implement format_help function in src/cli/formatter.py: return complete command list with syntax and examples per contracts/commands.md
- [X] T024 [US5] Implement format_goodbye function in src/cli/formatter.py: return "Goodbye! All todos have been cleared from memory."
- [X] T025 [US5] Integrate help command handler in src/main.py: call formatter.format_help, display result
- [X] T026 [US5] Integrate exit command handler in src/main.py: call formatter.format_goodbye, display result, break loop

**Checkpoint**: Help and exit functionality complete - application is now self-documenting and cleanly closeable

---

## Phase 5: User Story 2 - Mark Todos Complete (Priority: P2)

**Goal**: Enable users to mark todos as complete to track progress

**Independent Test**: Add several todos, mark specific ones complete by ID, view list to confirm status changed

### Implementation for User Story 2

- [X] T027 [US2] Implement TodoService.complete_todo(todo_id) method in src/services/todo_service.py: set completed=True, return (success, message)
- [X] T028 [US2] Handle idempotent completion in TodoService.complete_todo: if already complete, return success with "Todo {id} is already complete"
- [X] T029 [US2] Implement parse_command for "complete" command in src/cli/parser.py: extract and validate todo ID
- [X] T030 [US2] Implement format_complete_success function in src/cli/formatter.py: return "Todo {id} marked as complete"
- [X] T031 [US2] Integrate complete command handler in src/main.py: call TodoService.complete_todo, display formatted result

**Checkpoint**: Completion tracking functional - users can now mark todos as done

---

## Phase 6: User Story 3 - Update Todo Details (Priority: P3)

**Goal**: Allow users to modify todo title and/or description

**Independent Test**: Add todo, update its title and/or description by ID, view to confirm changes applied

### Implementation for User Story 3

- [X] T032 [US3] Implement TodoService.update_todo(todo_id, title, description) method in src/services/todo_service.py: update fields if provided and non-empty, return (success, message)
- [X] T033 [US3] Handle partial updates in TodoService.update_todo: if title/description not provided or empty, keep existing value
- [X] T034 [US3] Implement parse_command for "update" command in src/cli/parser.py: extract todo ID, new title, and optional new description
- [X] T035 [US3] Implement format_update_success function in src/cli/formatter.py: return "Todo {id} updated successfully"
- [X] T036 [US3] Integrate update command handler in src/main.py: call TodoService.update_todo, display formatted result

**Checkpoint**: Update functionality complete - users can modify existing todos

---

## Phase 7: User Story 4 - Delete Todos (Priority: P4)

**Goal**: Enable users to remove unwanted todos

**Independent Test**: Add several todos, delete specific ones by ID, view list to confirm removed

### Implementation for User Story 4

- [X] T037 [US4] Implement TodoService.delete_todo(todo_id) method in src/services/todo_service.py: remove from _todos dict, return (success, message)
- [X] T038 [US4] Verify ID non-reuse in TodoService: _next_id counter never decrements, IDs never reused
- [X] T039 [US4] Implement parse_command for "delete" command in src/cli/parser.py: extract and validate todo ID
- [X] T040 [US4] Implement format_delete_success function in src/cli/formatter.py: return "Todo {id} deleted successfully"
- [X] T041 [US4] Integrate delete command handler in src/main.py: call TodoService.delete_todo, display formatted result

**Checkpoint**: Deletion complete - users can remove todos

---

## Phase 8: Error Handling & Edge Cases

**Purpose**: Implement robust error handling for all edge cases identified in spec

- [X] T042 [P] Implement format_error function in src/cli/formatter.py: return "Error: {message}" format
- [X] T043 [P] Add invalid command handler in src/main.py: display "Error: Unknown command '<cmd>'. Type 'help' for available commands."
- [X] T044 [P] Add empty input handler in src/main.py: on empty string, continue loop without error
- [X] T045 [P] Add ID validation in parser.py: return error for non-numeric IDs ("Invalid ID format, please provide a number")
- [X] T046 [P] Add case-insensitive command matching in parser.py: convert command to lowercase before matching
- [X] T047 Add "todo not found" error handling for all ID-based commands in TodoService methods
- [X] T048 Add title validation error handling in TodoService.add_todo: check for empty/whitespace-only titles
- [X] T049 Add title validation error handling in TodoService.update_todo: check for empty/whitespace-only new titles

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Final touches and comprehensive verification

- [X] T050 [P] Add application welcome banner to src/main.py: display app name and "Type 'help' for available commands"
- [X] T051 [P] Add command prompt symbol to src/main.py: display "> " before reading input
- [X] T052 [P] Review all error messages for clarity and consistency with contracts/commands.md
- [X] T053 Create manual test plan in tests/manual_test_plan.md with checklist for all acceptance scenarios from spec.md
- [X] T054 Execute manual verification for User Story 1 (Add and View) using tests/manual_test_plan.md
- [X] T055 Execute manual verification for User Story 2 (Mark Complete) using tests/manual_test_plan.md
- [X] T056 Execute manual verification for User Story 3 (Update) using tests/manual_test_plan.md
- [X] T057 Execute manual verification for User Story 4 (Delete) using tests/manual_test_plan.md
- [X] T058 Execute manual verification for User Story 5 (Help and Exit) using tests/manual_test_plan.md
- [X] T059 Execute edge case testing per spec.md edge cases section
- [X] T060 [P] Update README.md with final usage instructions matching quickstart.md
- [X] T061 Verify constitutional compliance: no file I/O, no external dependencies, simple patterns, graceful errors

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion
  - User Story 1 (Phase 3): Can start after Foundational - No dependencies on other stories
  - User Story 5 (Phase 4): Can start after Foundational - No dependencies on other stories
  - User Story 2 (Phase 5): Can start after Foundational - No dependencies on other stories
  - User Story 3 (Phase 6): Can start after Foundational - No dependencies on other stories
  - User Story 4 (Phase 7): Can start after Foundational - No dependencies on other stories
- **Error Handling (Phase 8)**: Can proceed in parallel with user stories (tasks marked [P])
- **Polish (Phase 9)**: Depends on all user stories being complete

### User Story Dependencies

All user stories are **INDEPENDENT** after Foundational phase:
- **User Story 1 (P1)**: Add and View - MVP core, no dependencies
- **User Story 5 (P1)**: Help and Exit - Independent, no dependencies
- **User Story 2 (P2)**: Complete - Independent, uses only TodoService.get_todo and new complete_todo method
- **User Story 3 (P3)**: Update - Independent, uses only TodoService.get_todo and new update_todo method
- **User Story 4 (P4)**: Delete - Independent, uses only TodoService.get_todo and new delete_todo method

### Within Each User Story

- Parser implementations can run in parallel (different commands)
- Formatter implementations can run in parallel (different functions)
- Service methods run sequentially (modify same class)
- Integration in main.py runs sequentially (modify same file)

### Parallel Opportunities

**Phase 1 (Setup)** - All tasks can run in parallel:
```bash
Task T002: Create all __init__.py files
Task T003: Create tests/ directory
Task T004: Create README.md
```

**Phase 2 (Foundational)** - Some parallelization:
```bash
# Parallel group 1:
Task T005: Create Todo model
Task T011: Create parser skeleton
Task T012: Create formatter skeleton

# Sequential after T005:
Task T006: Add validation to Todo model

# Sequential after T006:
Task T007: Create TodoService class
Task T008: Implement add_todo
Task T009: Implement get_all_todos
Task T010: Implement get_todo
```

**Phase 3 (User Story 1)** - Parser and formatter in parallel:
```bash
# Parallel group:
Task T013: Implement add command parser
Task T014: Implement list command parser
Task T015: Implement format_todo_list
Task T016: Implement format_empty_list
Task T017: Implement format_success

# Sequential after above:
Task T018: Create main loop
Task T019: Integrate add handler
Task T020: Integrate list handler
```

**Phase 4 (User Story 5)** - Parser and formatter in parallel:
```bash
# Parallel group:
Task T021: Implement help command parser
Task T022: Implement exit command parser
Task T023: Implement format_help
Task T024: Implement format_goodbye

# Sequential after above:
Task T025: Integrate help handler
Task T026: Integrate exit handler
```

**Phases 5, 6, 7 (User Stories 2, 3, 4)** - Can run COMPLETELY IN PARALLEL:
```bash
# All three user stories can be implemented simultaneously by different developers:
User Story 2 team: Tasks T027-T031 (complete functionality)
User Story 3 team: Tasks T032-T036 (update functionality)
User Story 4 team: Tasks T037-T041 (delete functionality)
```

**Phase 8 (Error Handling)** - Most tasks parallel:
```bash
# All [P] tasks can run in parallel:
Task T042: Implement format_error
Task T043: Add invalid command handler
Task T044: Add empty input handler
Task T045: Add ID validation
Task T046: Add case-insensitive matching
```

**Phase 9 (Polish)** - Verification runs sequentially, but can be parallelized across user stories:
```bash
# Parallel documentation:
Task T050: Add welcome banner
Task T051: Add prompt symbol
Task T052: Review error messages
Task T060: Update README

# Parallel testing (one per story):
Task T054: Test User Story 1
Task T055: Test User Story 2
Task T056: Test User Story 3
Task T057: Test User Story 4
Task T058: Test User Story 5
Task T059: Test edge cases
```

---

## Implementation Strategy

### MVP First (User Story 1 + User Story 5 Only)

**Recommended approach for fastest path to working product**:

1. Complete Phase 1: Setup (tasks T001-T004)
2. Complete Phase 2: Foundational (tasks T005-T012) - CRITICAL
3. Complete Phase 3: User Story 1 (tasks T013-T020) - Add and View todos
4. Complete Phase 4: User Story 5 (tasks T021-T026) - Help and Exit
5. Add basic error handling (tasks T042-T044, T046)
6. **STOP and VALIDATE**: Test MVP independently
7. Demo/deploy if ready

**MVP Delivers**:
- Add todos with title and description
- View all todos with IDs and status
- See available commands with help
- Exit application gracefully
- Handle basic errors (invalid commands, empty input)

### Incremental Delivery

After MVP, add features incrementally:

1. **Iteration 1 (MVP)**: Setup + Foundational + US1 + US5 + Basic Errors → Deploy
2. **Iteration 2**: Add US2 (Complete) → Test independently → Deploy
3. **Iteration 3**: Add US3 (Update) → Test independently → Deploy
4. **Iteration 4**: Add US4 (Delete) → Test independently → Deploy
5. **Iteration 5**: Complete error handling (Phase 8) → Deploy
6. **Iteration 6**: Polish and final testing (Phase 9) → Deploy

Each iteration adds value without breaking previous features.

### Parallel Team Strategy

With multiple developers, maximize parallelization:

**Week 1**:
- All developers: Complete Phase 1 and Phase 2 together
- Once Foundational is done, split work:
  - Developer A: User Story 1 (Phase 3)
  - Developer B: User Story 5 (Phase 4)
  - Developer C: Error handling (Phase 8, tasks T042-T046)

**Week 2**:
- Developer A: User Story 2 (Phase 5)
- Developer B: User Story 3 (Phase 6)
- Developer C: User Story 4 (Phase 7)

**Week 3**:
- All developers: Polish and comprehensive testing (Phase 9)

---

## Notes

- **[P] tasks**: Different files or independent logic, no dependencies on incomplete tasks
- **[Story] label**: Maps task to specific user story for traceability and independent testing
- Each user story should be independently completable and testable
- No automated tests in Phase I (manual verification per spec)
- Commit after each completed user story or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence

---

## Task Summary

**Total Tasks**: 61

**By Phase**:
- Phase 1 (Setup): 4 tasks
- Phase 2 (Foundational): 8 tasks
- Phase 3 (User Story 1 - P1): 8 tasks
- Phase 4 (User Story 5 - P1): 6 tasks
- Phase 5 (User Story 2 - P2): 5 tasks
- Phase 6 (User Story 3 - P3): 5 tasks
- Phase 7 (User Story 4 - P4): 5 tasks
- Phase 8 (Error Handling): 8 tasks
- Phase 9 (Polish): 12 tasks

**By User Story**:
- Setup/Infrastructure: 12 tasks
- User Story 1 (Add and View): 8 tasks
- User Story 5 (Help and Exit): 6 tasks
- User Story 2 (Complete): 5 tasks
- User Story 3 (Update): 5 tasks
- User Story 4 (Delete): 5 tasks
- Error Handling: 8 tasks
- Testing/Polish: 12 tasks

**Parallel Opportunities**: 23 tasks marked [P] can run in parallel

**MVP Scope**: Phases 1-4 + basic errors = ~30 tasks for minimum viable product

**Independent Test Criteria**:
- User Story 1: Launch app, add todos, view list → All appear correctly
- User Story 5: Run help → See commands; Run exit → Clean termination
- User Story 2: Add todos, mark complete by ID, view → Status changed
- User Story 3: Add todo, update by ID, view → Changes applied
- User Story 4: Add todos, delete by ID, view → Removed from list

---

## Constitutional Compliance Checklist

Before marking Phase I complete, verify:

- [ ] ✅ **Simplicity Over Abstraction**: No complex patterns, dataclass used, simple functions
- [ ] ✅ **In-Memory First**: No file I/O, no database, dict storage only
- [ ] ✅ **Command-Driven Interface**: 7 text commands, explicit parsing, deterministic
- [ ] ✅ **Graceful Error Handling**: All errors return messages, no crashes
- [ ] ✅ **Readability for Juniors**: Clear names, simple structure, standard patterns
- [ ] ✅ **Spec-Driven Development**: All tasks trace to spec requirements
- [ ] ✅ **No Forbidden Technologies**: No web frameworks, no databases, no external libs

**Phase I Complete**: All tasks done, all user stories tested, constitutional compliance verified
