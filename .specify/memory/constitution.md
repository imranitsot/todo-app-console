<!--
Sync Impact Report:
- Version Change: Initial → 1.0.0
- Rationale: Initial constitution creation for Phase I Todo Application
- New Principles Added:
  1. Simplicity Over Abstraction
  2. In-Memory First
  3. Command-Driven Interface
  4. Test-Driven Development
  5. Graceful Error Handling
  6. Readability for Juniors
  7. Spec-Driven Development
- Templates Status:
  ✅ spec-template.md - Reviewed, aligns with principles (user stories, independent testing, clear requirements)
  ✅ plan-template.md - Reviewed, aligns with principles (constitution check section present)
  ✅ tasks-template.md - Reviewed, aligns with principles (testable tasks, clear file paths, TDD flow)
- Follow-up TODOs: None
-->

# In-Memory Console Todo Application Constitution

## Core Principles

### I. Simplicity Over Abstraction

**Rule**: Choose straightforward implementations over clever or abstract solutions. Code must be readable by junior-to-intermediate Python developers without requiring deep language knowledge or design pattern expertise.

**This Means**:
- No abstract base classes unless absolutely necessary
- No meta-programming or decorators beyond standard library basics
- Prefer explicit code over implicit magic
- Functions over classes when state is not required
- Direct implementations over framework abstractions

**Rationale**: Phase I exists to establish correct domain logic and serve as a foundation for future phases. Complexity added now multiplies through all future phases. Simple code is easier to extend, test, and maintain.

### II. In-Memory First

**Rule**: All data MUST exist only in memory during runtime. No persistence mechanisms are permitted in Phase I.

**This Means**:
- No file I/O (JSON, CSV, pickle, etc.)
- No database connections (SQLite, PostgreSQL, etc.)
- No external storage services
- Data structures must be native Python (lists, dicts, dataclasses)
- Data is lost when program exits (by design)
- Each todo MUST have a unique identifier

**Rationale**: In-memory storage enforces focus on correct business logic without the complexity of persistence. Phase II will add database persistence, but the domain logic designed here must work independently of storage mechanism.

### III. Command-Driven Interface

**Rule**: All user interactions MUST happen through explicit commands in a console interface. Commands must be self-describing and predictable.

**This Means**:
- Commands accept explicit arguments (no implicit state beyond current todos)
- Invalid commands must not crash the program
- Help command must list all supported actions
- Output must be plain text suitable for console display
- Same input must produce same output (deterministic behavior)
- Commands must be documented with usage examples

**Rationale**: A command-driven interface creates clear contracts between user intent and system behavior. This establishes a foundation for Phase III's AI-powered interface, which will translate natural language to these same commands.

### IV. Test-Driven Development (TDD)

**Rule**: All feature implementations MUST follow red-green-refactor cycle. Tests are written first, must fail, then implementation makes them pass.

**This Means**:
- Write test cases before implementation code
- Verify tests fail for the right reason
- Implement only enough code to make tests pass
- Refactor with test safety net
- Tests must be runnable without modifying production code
- Logic must be testable (pure functions preferred)

**Rationale**: TDD enforces correctness from the start and creates living documentation of expected behavior. Since Phase I establishes domain logic for all future phases, test-verified behavior is critical.

### V. Graceful Error Handling

**Rule**: Errors MUST fail gracefully with human-readable messages. Invalid input must not crash the program or leave it in an inconsistent state.

**This Means**:
- Validate input before processing
- Use exceptions only for exceptional conditions
- Return error messages as strings, not stack traces
- Maintain consistent state even when operations fail
- Document expected error conditions
- No silent failures

**Rationale**: A console application must be robust to user mistakes. Clear error messages reduce user frustration and create a better foundation for the conversational AI interface in Phase III.

### VI. Readability for Juniors

**Rule**: Code must be understandable by developers with 1-2 years of Python experience. Favor explicit over clever.

**This Means**:
- Use clear, descriptive names for functions and variables
- Keep functions short and single-purpose
- Avoid language features beyond Python basics (comprehensions, context managers, dataclasses)
- Add inline comments only where logic is non-obvious
- Function signatures must be self-documenting
- Type hints encouraged but not required

**Rationale**: This codebase will serve as a teaching example through multiple architectural phases. Readable code accelerates onboarding and reduces maintenance burden.

### VII. Spec-Driven Development

**Rule**: All features MUST follow written specifications. Implementation without a spec is forbidden.

**This Means**:
- Every command must be specified before implementation
- Specs define behavior, edge cases, and success criteria
- Implementation must match spec exactly
- Spec changes require documentation and approval
- No "just trying something" or exploratory coding

**Rationale**: Spec-driven development ensures shared understanding between implementer and stakeholder. It creates a paper trail of decisions and prevents scope creep. This discipline is essential for the multi-phase architecture of this project.

## Phase I Constraints

### Technology Restrictions

**Forbidden in Phase I**:
- Web frameworks (FastAPI, Flask, Django, Next.js, React, etc.)
- Database systems (PostgreSQL, MySQL, SQLite, MongoDB, Redis, etc.)
- File persistence (JSON, CSV, pickle, YAML, TOML, etc.)
- External APIs or network calls
- Authentication or authorization systems
- Multi-user or concurrent access
- AI/LLM integrations
- Container technologies (Docker, Kubernetes)
- Cloud services (AWS, GCP, Azure)

**Permitted**:
- Python 3.10+ standard library
- Type hints (typing module)
- Dataclasses for domain models
- Built-in data structures (list, dict, set)
- Standard testing libraries (unittest, pytest)

**Rationale**: Restrictions force focus on domain logic and command structure. Each forbidden technology will be added in future phases with proper architectural justification.

### Data Rules

**Todo Domain Entity**:
- Each todo MUST have a unique identifier
- Identifier generation must be deterministic and collision-free
- Todos exist only during program execution
- No hidden state or side effects

**State Management**:
- Application state limited to in-memory todo collection
- No global mutable state unless justified
- State changes must be explicit and traceable

### Command Interface Standards

**All Commands Must**:
- Accept explicit parameters (no implicit context)
- Validate input before execution
- Return success/failure status
- Produce human-readable output
- Be documented with examples
- Handle errors gracefully

**Prohibited**:
- Commands with hidden side effects
- Commands requiring interactive prompts
- Commands depending on command history
- Commands with non-deterministic output

## Quality Gates

### Before Any Implementation

- [ ] Feature specification written and approved
- [ ] Edge cases documented
- [ ] Success criteria defined
- [ ] Test cases written
- [ ] Constitution compliance verified

### Before Merge/Commit

- [ ] All tests pass
- [ ] No external dependencies added
- [ ] Error handling implemented
- [ ] Documentation updated
- [ ] Code reviewed for readability

### Definition of Done

- [ ] Implementation matches specification exactly
- [ ] All tests pass
- [ ] Error cases handled gracefully
- [ ] Help documentation updated
- [ ] Code is readable by junior developers
- [ ] No Phase I constraints violated

## Forward Compatibility

### Design for Future Phases

Phase I must intentionally prepare for (without implementing):

**Phase II: FastAPI + SQLModel Backend**
- Domain logic must be storage-agnostic
- Command handlers must be separable from console interface
- Todo entity structure must map cleanly to database models

**Phase III: AI-Powered Conversational Interface**
- Commands must have clear intent and parameters
- Command structure must be parseable by LLM
- Error messages must be suitable for natural language context

**Phase IV-V: Containerized and Cloud-Native**
- No hardcoded paths or environment assumptions
- Configuration must be externalizable
- Stateless command execution preferred

**How to Achieve Forward Compatibility**:
- Separate domain logic from interface logic
- Use clear abstractions between layers (even if simple now)
- Design todo entity as if it will be persisted
- Write tests that would work with any storage backend

## Governance

### Amendment Process

1. Proposed changes must be documented with rationale
2. Changes must be reviewed against all phases (I-V)
3. Impact on existing code must be assessed
4. Constitution version must be incremented appropriately
5. All dependent templates and documentation must be updated

### Version Semantics

- **MAJOR**: Backward-incompatible principle changes or removals
- **MINOR**: New principles added or significant guidance expansions
- **PATCH**: Clarifications, wording improvements, typo fixes

### Compliance

- All PRs must verify compliance with constitution
- Violations must be explicitly justified and documented
- Constitution supersedes all other practices
- When in doubt, choose simpler approach

### Architectural Decisions

When making significant architectural decisions during planning or implementation:
- Document decision, alternatives considered, and rationale
- Suggest creating ADR: "📋 Architectural decision detected: [brief]. Document? Run `/sp.adr <title>`"
- Wait for explicit user approval before creating ADR
- Group related decisions when appropriate

**Version**: 1.0.0 | **Ratified**: 2026-01-01 | **Last Amended**: 2026-01-01
