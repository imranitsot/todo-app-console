# Implementation Plan: In-Memory Console Todo Application

**Branch**: `001-console-todo-app` | **Date**: 2026-01-01 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-console-todo-app/spec.md`

## Summary

Build a console-based todo application that runs entirely in memory, following a layered architecture with clear separation between domain models, business logic, and interface layers. The application provides CRUD operations for todos through a command-line interface, with all data stored in native Python data structures and lost on exit. This Phase I implementation establishes clean domain logic and architectural patterns that will support database persistence (Phase II) and AI-powered interfaces (Phase III) without requiring refactoring.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Python standard library only (no external packages)
**Storage**: In-memory (native Python data structures: list, dict, dataclass)
**Testing**: Manual verification (automated testing deferred to Phase II)
**Target Platform**: Cross-platform console (Windows, macOS, Linux)
**Project Type**: Single console application
**Performance Goals**: Handle 1000+ todos without degradation, commands complete in <5 seconds
**Constraints**: No file I/O, no databases, no external libraries, no web frameworks, no persistence
**Scale/Scope**: Single-user, single-session, ~500 lines of code across 4-5 modules

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Principle I: Simplicity Over Abstraction
- ✅ **PASS**: Design uses dataclasses for domain model, simple functions for operations
- ✅ **PASS**: No abstract base classes, no meta-programming, no decorators
- ✅ **PASS**: Direct command-to-action mapping without complex patterns

### Principle II: In-Memory First
- ✅ **PASS**: All data stored in Python list/dict structures
- ✅ **PASS**: No file I/O, no database connections, no persistence
- ✅ **PASS**: Sequential integer IDs starting from 1

### Principle III: Command-Driven Interface
- ✅ **PASS**: Text-based commands (add, list, update, delete, complete, help, exit)
- ✅ **PASS**: Explicit command parsing with argument validation
- ✅ **PASS**: Deterministic behavior specified for all commands

### Principle IV: Test-Driven Development
- ⚠️ **DEFERRED**: Automated testing explicitly deferred to Phase II per spec
- ✅ **PASS**: Manual verification checklist defined for all features
- ✅ **PASS**: Acceptance scenarios in spec enable future test generation

### Principle V: Graceful Error Handling
- ✅ **PASS**: All error scenarios identified in spec edge cases
- ✅ **PASS**: Error messages specified as human-readable strings
- ✅ **PASS**: No crashes required for invalid input

### Principle VI: Readability for Juniors
- ✅ **PASS**: Simple module structure with clear responsibilities
- ✅ **PASS**: Descriptive function names, minimal nesting
- ✅ **PASS**: Standard Python patterns only (no advanced features)

### Principle VII: Spec-Driven Development
- ✅ **PASS**: Complete specification with 17 functional requirements
- ✅ **PASS**: All acceptance scenarios defined before implementation
- ✅ **PASS**: This plan derived directly from approved spec

### Technology Restrictions (Phase I Constraints)
- ✅ **PASS**: No web frameworks
- ✅ **PASS**: No database systems
- ✅ **PASS**: No file persistence
- ✅ **PASS**: No external APIs
- ✅ **PASS**: No authentication
- ✅ **PASS**: No AI/LLM integration
- ✅ **PASS**: No containerization

**Overall Status**: ✅ **CONSTITUTIONAL - PROCEED**

## Project Structure

### Documentation (this feature)

```text
specs/001-console-todo-app/
├── spec.md              # Feature specification (complete)
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (architecture decisions)
├── data-model.md        # Phase 1 output (Todo entity definition)
├── quickstart.md        # Phase 1 output (user guide)
├── contracts/           # Phase 1 output (command contracts)
│   └── commands.md      # Command interface specification
├── checklists/
│   └── requirements.md  # Specification quality checklist (complete)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── __init__.py          # Package marker
├── main.py              # Application entry point and command loop
├── models/
│   ├── __init__.py
│   └── todo.py          # Todo domain model (dataclass)
├── services/
│   ├── __init__.py
│   └── todo_service.py  # Todo business logic and in-memory storage
└── cli/
    ├── __init__.py
    ├── parser.py        # Command parsing and validation
    └── formatter.py     # Console output formatting

tests/
├── __init__.py
├── manual_test_plan.md  # Manual verification checklist
└── (unit/integration tests deferred to Phase II)
```

**Structure Decision**: Selected "Single project" structure (Option 1 from template). This is a console application with no web or mobile components. The `src/` directory contains all source code organized by responsibility: `models/` for domain entities, `services/` for business logic, `cli/` for interface layer. Entry point is `src/main.py`. This structure supports clean migration to FastAPI (Phase II) by extracting service layer to API routes and replacing CLI with HTTP endpoints.

## Complexity Tracking

> No constitutional violations - this section intentionally left empty.

---

## Phase 0: Outline & Research

### Research Questions

Based on Technical Context, the following areas require architectural decisions:

1. **Command Parsing Strategy**: How to parse user input into structured commands with arguments?
2. **ID Generation**: How to generate and manage sequential todo IDs?
3. **Data Storage Structure**: List vs dict for in-memory todo storage?
4. **Error Handling Pattern**: Return values vs exceptions for validation errors?
5. **Forward Compatibility**: How to structure code for easy Phase II database migration?

### Research Tasks

No external research needed - all decisions can be made based on constitutional principles and Python standard practices.

---

## Phase 0 Output: research.md

✅ **Complete**: See [research.md](./research.md)

**Key Decisions**:
1. Command Parsing: String splitting with case-insensitive matching
2. ID Generation: Counter variable starting at 1, incremented on each add
3. Data Storage: Dictionary mapping ID → Todo object
4. Error Handling: Return `(success: bool, message: str)` tuples
5. Forward Compatibility: Service layer abstraction with domain model separation

**Architecture**:
- **Layers**: CLI → Service → Domain Model → Storage
- **Storage**: Dict in service class (Phase I) → Database (Phase II)
- **Module Organization**: models/, services/, cli/, main.py

---

## Phase 1: Design & Contracts

### Phase 1 Outputs

✅ **data-model.md**: Complete domain model specification
- Todo entity with 4 attributes (id, title, description, completed)
- Validation rules and business logic
- Python dataclass implementation
- Forward compatibility with SQLModel

✅ **contracts/commands.md**: Complete command interface contract
- 7 commands with full specifications (add, list, update, delete, complete, help, exit)
- All success/error responses defined
- Service layer mapping
- Forward compatibility with REST APIs

✅ **quickstart.md**: User-facing quick start guide
- Installation instructions
- Basic usage examples
- All commands documented
- Troubleshooting guide
- Example session walkthrough

### Agent Context Update

✅ **CLAUDE.md updated**: Technology stack added
- Python 3.13+
- Python standard library only
- In-memory data structures (list, dict, dataclass)

### Constitution Re-check (Post-Design)

After Phase 1 design, re-validating constitutional compliance:

#### Principle I: Simplicity Over Abstraction
- ✅ **PASS**: Dataclass for model, simple functions for operations, no complex patterns

#### Principle II: In-Memory First
- ✅ **PASS**: Dict storage, no file I/O, no database, data lost on exit

#### Principle III: Command-Driven Interface
- ✅ **PASS**: 7 text commands, explicit parsing, deterministic behavior

#### Principle IV: Test-Driven Development
- ⚠️ **DEFERRED**: Manual testing in Phase I (automated testing in Phase II)
- ✅ **PASS**: Acceptance scenarios enable future test generation

#### Principle V: Graceful Error Handling
- ✅ **PASS**: All error messages defined in contracts, no crashes specified

#### Principle VI: Readability for Juniors
- ✅ **PASS**: Simple module structure, clear names, standard patterns

#### Principle VII: Spec-Driven Development
- ✅ **PASS**: Design artifacts derived from specification requirements

**Overall Status**: ✅ **CONSTITUTIONAL - DESIGN APPROVED**

---

## Phase 2: Task Generation

Phase 2 will be completed by running `/sp.tasks` command, which will:
1. Read spec.md, plan.md, research.md, data-model.md, contracts/commands.md
2. Generate tasks.md with:
   - Setup phase (project structure)
   - Foundational phase (base infrastructure)
   - User story phases (P1, P2, P3, P4, P1 per priorities)
   - Polish phase (documentation, manual testing)
3. Organize tasks by user story for independent implementation
4. Mark tasks for parallel execution where possible
5. Include manual test plan aligned with acceptance scenarios

**Next Command**: `/sp.tasks`

---

## Summary

**Branch**: `001-console-todo-app`
**Status**: ✅ Planning Complete - Ready for Task Generation

**Artifacts Created**:
- ✅ plan.md (this file)
- ✅ research.md (architectural decisions)
- ✅ data-model.md (Todo domain model)
- ✅ contracts/commands.md (command specifications)
- ✅ quickstart.md (user guide)
- ✅ CLAUDE.md updated (agent context)

**Constitutional Status**: ✅ All principles validated

**Next Steps**:
1. Run `/sp.tasks` to generate implementation task list
2. Execute tasks following TDD principles (where applicable)
3. Perform manual verification per acceptance scenarios
4. Create commit when ready

**Forward Compatibility Verified**:
- Service layer can be reused in FastAPI (Phase II)
- Domain model maps to SQLModel (Phase II)
- Command structure translates to REST APIs (Phase II)
- Architecture supports AI interface (Phase III)

---

## Appendix: File Locations

All planning artifacts are in `specs/001-console-todo-app/`:

```
specs/001-console-todo-app/
├── spec.md                    # Feature specification (input)
├── plan.md                    # This file (output)
├── research.md                # Architecture decisions (output)
├── data-model.md              # Domain model (output)
├── quickstart.md              # User guide (output)
├── contracts/
│   └── commands.md            # Command contracts (output)
├── checklists/
│   └── requirements.md        # Spec validation (complete)
└── tasks.md                   # To be generated by /sp.tasks

```

Implementation will be in repository root under `src/` directory per project structure defined above.
