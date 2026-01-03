# Manual Test Plan: Console Todo Application

**Date**: 2026-01-01
**Version**: Phase I
**Status**: Ready for execution

## Prerequisites

- Python 3.13+ installed
- Application located at `src/main.py`
- Run command: `python src/main.py`

---

## User Story 1: Add and View Todos (Priority: P1)

### Acceptance Scenario 1: Add todo with title only
- [ ] Launch application: `python src/main.py`
- [ ] Enter command: `add "Buy groceries"`
- [ ] **Expected**: System confirms "Todo added successfully with ID 1"
- [ ] Enter command: `list`
- [ ] **Expected**: Todo appears with ID 1, title "Buy groceries", status "Incomplete"

### Acceptance Scenario 2: View multiple todos
- [ ] Add 3 todos using different titles
- [ ] Enter command: `list`
- [ ] **Expected**: All 3 todos display with IDs, titles, and status

### Acceptance Scenario 3: Empty list message
- [ ] Launch fresh application session
- [ ] Enter command: `list`
- [ ] **Expected**: Message "No todos found. Use 'add \"<title>\"' to create one."

### Acceptance Scenario 4: Add todo with description
- [ ] Enter command: `add "Finish report" "Complete quarterly sales analysis"`
- [ ] **Expected**: Confirmation message with ID
- [ ] Enter command: `list`
- [ ] **Expected**: Todo displays with title and indented description line

### Edge Cases - User Story 1
- [ ] Empty title: `add ""` → Error: "Title cannot be empty"
- [ ] Whitespace title: `add "   "` → Error: "Title cannot be empty"
- [ ] Empty command: Press Enter without typing → Continue without error
- [ ] Title with quotes: `add "Task \"quoted\" here"` → Handles correctly

**Status**: [ ] PASS / [ ] FAIL

---

## User Story 5: Access Help and Exit (Priority: P1)

### Acceptance Scenario 1: Display help
- [ ] Enter command: `help`
- [ ] **Expected**: Full list of commands with examples displayed

### Acceptance Scenario 2: Invalid command shows helpful message
- [ ] Enter command: `xyz`
- [ ] **Expected**: Error message "Unknown command 'xyz'. Type 'help' for available commands."

### Acceptance Scenario 3: Exit gracefully
- [ ] Enter command: `exit`
- [ ] **Expected**: Message "Goodbye! All todos have been cleared from memory."
- [ ] Application terminates cleanly

### Acceptance Scenario 4: Command loop continues
- [ ] Execute any valid command (e.g., `list`)
- [ ] **Expected**: Returns to prompt "> " ready for next command

### Edge Cases - User Story 5
- [ ] Case insensitive commands: `HELP`, `Help`, `help` all work
- [ ] Case insensitive exit: `EXIT`, `Exit`, `exit` all work

**Status**: [ ] PASS / [ ] FAIL

---

## User Story 2: Mark Todos Complete (Priority: P2)

### Acceptance Scenario 1: Complete a todo
- [ ] Add todo: `add "Task 1"`
- [ ] Note the ID (should be 1)
- [ ] Enter command: `complete 1`
- [ ] **Expected**: Message "Todo 1 marked as complete"
- [ ] Enter command: `list`
- [ ] **Expected**: Todo 1 shows status "Complete"

### Acceptance Scenario 2: Idempotent completion
- [ ] Complete already-complete todo: `complete 1`
- [ ] **Expected**: Message "Todo 1 is already complete"
- [ ] No error, graceful handling

### Acceptance Scenario 3: Non-existent ID
- [ ] Enter command: `complete 999`
- [ ] **Expected**: Error "Todo with ID 999 not found"
- [ ] Application continues running

### Acceptance Scenario 4: Mixed statuses display
- [ ] Add 3 todos
- [ ] Complete todo 1 and 3
- [ ] Enter command: `list`
- [ ] **Expected**: Todo 1 and 3 show "Complete", todo 2 shows "Incomplete"

### Edge Cases - User Story 2
- [ ] Invalid ID format: `complete abc` → Error "Invalid ID format"
- [ ] Missing ID: `complete` → Error with usage message
- [ ] Negative ID: `complete -1` → Error "Todo with ID -1 not found"

**Status**: [ ] PASS / [ ] FAIL

---

## User Story 3: Update Todo Details (Priority: P3)

### Acceptance Scenario 1: Update title
- [ ] Add todo: `add "Old Title"`
- [ ] Note the ID
- [ ] Enter command: `update 1 "New Title"`
- [ ] **Expected**: Message "Todo 1 updated successfully"
- [ ] Enter command: `list`
- [ ] **Expected**: Todo 1 displays "New Title"

### Acceptance Scenario 2: Update title only (description unchanged)
- [ ] Add todo with description: `add "Title" "Description"`
- [ ] Update title: `update 1 "New Title"`
- [ ] Enter command: `list`
- [ ] **Expected**: Title changed, description remains "Description"

### Acceptance Scenario 3: Update description only
- [ ] Update with new description: `update 1 "Title" "New Description"`
- [ ] Enter command: `list`
- [ ] **Expected**: Both title and description updated

### Acceptance Scenario 4: Non-existent ID
- [ ] Enter command: `update 999 "Title"`
- [ ] **Expected**: Error "Todo with ID 999 not found"

### Edge Cases - User Story 3
- [ ] Empty title: `update 1 ""` → Error "Title cannot be empty"
- [ ] Invalid ID: `update abc "Title"` → Error "Invalid ID format"
- [ ] Missing arguments: `update 1` → Error with usage message

**Status**: [ ] PASS / [ ] FAIL

---

## User Story 4: Delete Todos (Priority: P4)

### Acceptance Scenario 1: Delete todo
- [ ] Add todos and note IDs
- [ ] Enter command: `delete 1`
- [ ] **Expected**: Message "Todo 1 deleted successfully"
- [ ] Enter command: `list`
- [ ] **Expected**: Todo 1 no longer appears

### Acceptance Scenario 2: Non-existent ID
- [ ] Enter command: `delete 999`
- [ ] **Expected**: Error "Todo with ID 999 not found"

### Acceptance Scenario 3: IDs not renumbered
- [ ] Add 5 todos (IDs 1-5)
- [ ] Delete todo 3
- [ ] Add new todo
- [ ] **Expected**: New todo gets ID 6 (not 3)

### Edge Cases - User Story 4
- [ ] Invalid ID: `delete abc` → Error "Invalid ID format"
- [ ] Missing ID: `delete` → Error with usage message
- [ ] Delete same ID twice: Second attempt returns "not found" error

**Status**: [ ] PASS / [ ] FAIL

---

## Integration Testing

### Full Workflow Test
- [ ] Launch application
- [ ] Add 3 todos with various titles and descriptions
- [ ] Complete 1 todo
- [ ] Update 1 todo
- [ ] Delete 1 todo
- [ ] List remaining todos
- [ ] Verify correct IDs, statuses, and content
- [ ] Exit application

**Status**: [ ] PASS / [ ] FAIL

---

## Performance Testing

### Stress Test
- [ ] Add 100 todos using a script or loop
- [ ] List todos - should complete in <2 seconds
- [ ] Complete/update/delete operations remain fast

**Status**: [ ] PASS / [ ] FAIL

---

## Constitutional Compliance

- [ ] No file I/O attempted (data lost on exit)
- [ ] No external dependencies used
- [ ] Simple code structure (readable)
- [ ] All errors handled gracefully (no crashes)
- [ ] Commands are case-insensitive

**Status**: [ ] PASS / [ ] FAIL

---

## Summary

**Total Test Scenarios**: 15 acceptance scenarios + edge cases
**Passed**: ___ / ___
**Failed**: ___ / ___
**Blocked**: ___ / ___

**Overall Status**: [ ] PASS / [ ] FAIL / [ ] BLOCKED

**Notes**:


**Tested By**: _______________
**Date**: _______________
