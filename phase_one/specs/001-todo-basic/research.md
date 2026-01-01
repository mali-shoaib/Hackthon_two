# Research Documentation: Todo Basic Level

**Feature**: Todo Basic Level - Core Essentials
**Branch**: `001-todo-basic`
**Date**: 2025-12-30
**Research Approach**: Research-concurrent (just-in-time decision-making)

## Overview

This document captures research findings and technical decisions made during the planning phase. All decisions are grounded in the feature specification requirements (FR-001 to FR-015) and align with the Basic Level scope (in-memory, console-only, no external dependencies).

## Research Task 1: Python Console I/O Best Practices

### Question
What's the recommended pattern for console menu systems in Python?

### Scope
- Input validation and error handling
- Cross-platform compatibility (Windows, macOS, Linux)
- User experience for REPL-style command prompt

### Research Findings

**Decision**: Use `input()` with command parsing loop and exception handling at UI boundary

**Pattern**:
- Main loop with `while True` for continuous session (per spec assumption: single session)
- `input()` function for reading user commands (built-in, cross-platform)
- Command parser to split input into action and arguments
- Try/except block at UI layer to catch domain/command exceptions
- Clear prompts: `todo> ` for command input
- UTF-8 encoding support via Python 3's default string handling

**Rationale**:
- `input()` is standard library, no dependencies required (aligns with Basic Level)
- Cross-platform: Works identically on Windows, macOS, Linux
- Simple to test: Can mock `input()` and capture `print()` output
- Meets FR-012 (error messages) and SC-008 (continuous operation)

**Alternatives Considered**:
- `cmd` module: Overkill for Basic Level, adds complexity
- `argparse` with CLI args: Doesn't support continuous session (per Decision 5 in plan.md)
- Third-party libraries (e.g., `click`, `prompt_toolkit`): Violates "no external dependencies" constraint

**Citation**: Feature specification assumption: "The application runs in a single session"; Python 3 documentation for `input()` function.

### Testing Pattern

**Mock stdin/stdout approach**:
```
# Test pattern (no code, just concept)
- Use unittest.mock.patch to replace input() and print()
- Simulate user input sequence
- Capture output and validate against expected format
- Verify error handling without manual interaction
```

**Rationale**: This pattern enables automated testing of console interactions without requiring manual user input, satisfying the acceptance test requirements.

## Research Task 2: Task ID Generation Strategy

### Question
How should task IDs be generated and managed in-memory?

### Scope
- ID uniqueness within session
- ID persistence across operations (add, delete)
- User-friendly IDs for console interaction

### Research Findings

**Decision**: Auto-incrementing integer counter starting from 1, IDs never reused

**Implementation Strategy**:
- TaskRepository maintains a `_next_id` counter (integer)
- Counter increments on each add operation
- Counter never decrements (IDs never reused, even after deletion)
- IDs are sequential: 1, 2, 3, ... (monotonically increasing)

**Rationale**:
- Spec assumption: "Task IDs are auto-incremented integers starting from 1"
- Spec assumption: "Task IDs are never reused even after deletion (monotonically increasing)"
- User-friendly: Short, memorable IDs (e.g., "1", "2") vs long UUIDs
- Simple implementation: Single integer variable
- Deterministic: IDs reflect creation order

**Alternatives Considered**:
1. **UUID**: Too long for console display, not user-friendly
2. **Timestamp-based**: Not guaranteed unique if tasks added in same millisecond
3. **ID reuse**: Violates spec assumption

**Tradeoffs**:
- ID gaps after deletion: Tasks 1, 3, 5 if 2 and 4 deleted (acceptable per spec)
- Not globally unique: Only unique within session (acceptable for in-memory Basic Level)
- Predictable: Sequential IDs (not a security concern for local console app)

**Citation**: Feature specification assumptions section; FR-003 (auto-generate unique task ID).

## Research Task 3: In-Memory Storage Pattern

### Question
What data structure provides efficient CRUD for tasks?

### Scope
- Fast lookups by ID (update, delete, toggle operations)
- Iteration for view all tasks
- Memory efficiency for up to 1000 tasks (per performance goal)

### Research Findings

**Decision**: Dictionary with integer keys mapping to Task objects: `{task_id: Task}`

**Structure**:
```
# Conceptual structure (no implementation code)
storage = {
    1: Task(id=1, title="Buy groceries", description="Milk, eggs", is_complete=False),
    2: Task(id=2, title="Call dentist", description="", is_complete=True),
    ...
}
```

**Rationale**:
- **O(1) lookup**: `storage[task_id]` is constant time for get/update/delete
- **O(n) iteration**: `storage.values()` for view all tasks (acceptable for 1000 tasks)
- **Order preservation**: Python 3.7+ dicts maintain insertion order (chronological task list)
- **Built-in**: Standard library, no dependencies
- **Memory efficient**: Negligible overhead for 1000 tasks (~100KB total)

**Performance Analysis**:
- Target: Sub-second response for all operations (SC-001, SC-002)
- Dictionary lookup: O(1) → ~1 microsecond
- Iteration over 1000 tasks: O(n) → ~1 millisecond
- Well within performance goals

**Alternatives Considered**:
1. **List with linear search**: O(n) lookup (slow for update/delete at scale)
2. **Custom index class**: Over-engineering for Basic Level
3. **OrderedDict**: Unnecessary (dict is ordered in Python 3.7+)

**Tradeoffs**:
- Memory: Dict uses ~30% more memory than list (negligible for 1000 tasks)
- Iteration order: Insertion order (not ID order after deletions, but acceptable)

**Citation**: Python 3.7+ documentation (dict ordering); performance goal from Technical Context (sub-second for 1000 tasks).

## Research Task 4: Testing Strategy for Console Apps

### Question
How to test console I/O without manual interaction?

### Scope
- Automated acceptance testing
- Mock stdin/stdout for input/output validation
- Traceability to spec acceptance scenarios

### Research Findings

**Decision**: Use `unittest.mock` to patch `input()` and capture `print()`, with pytest as test runner

**Testing Layers**:

1. **Unit Tests** (no I/O mocking needed):
   - Test Task entity: Validation, state transitions
   - Test TaskRepository: CRUD operations with in-memory dict
   - Test Command classes: Validation and execution logic
   - No console I/O involved

2. **Integration Tests** (mock I/O):
   - Mock `input()` to simulate user commands
   - Mock `print()` (via `unittest.mock.patch`) to capture output
   - Test workflows: add → view → update → delete
   - Verify command integration with repository

3. **Acceptance Tests** (mock I/O + spec scenarios):
   - One test per acceptance scenario (15 total from spec.md)
   - Mock user input sequence from Given-When-Then scenarios
   - Assert output matches expected format (✔/✖ symbols, messages)
   - Full traceability: test method name references scenario (e.g., `test_US1_scenario1`)

**Mock Pattern** (conceptual):
```
# Conceptual testing approach (no implementation)
with mock.patch('builtins.input', side_effect=['add "Buy milk"', 'view', 'quit']):
    with mock.patch('builtins.print') as mock_print:
        run_application()
        # Assert mock_print called with expected task list format
```

**Rationale**:
- **Automated**: No manual interaction required (meets testing requirement)
- **Repeatable**: Same input sequence produces same output
- **Fast**: Hundreds of tests run in seconds
- **pytest**: Standard Python test framework (FR requirement: "pytest")
- **Traceability**: Each test directly maps to acceptance scenario

**Alternatives Considered**:
1. **Manual testing only**: Not repeatable, slow, error-prone
2. **Subprocess with stdin redirection**: Slower, more complex, less control
3. **Third-party testing frameworks**: Violates "no external dependencies" (pytest is acceptable as test dependency)

**Citation**: Spec requirement for acceptance-criteria-based validation; FR-012 and FR-013 for output validation.

## Research Task 5: Error Message Standards

### Question
What makes error messages "clear and user-friendly" (per FR-012)?

### Scope
- Message format and structure
- Tone and language
- Actionability (what user should do)

### Research Findings

**Decision**: Use structured error format: `Error: [specific problem]. [optional guidance]`

**Error Message Guidelines**:

1. **Clarity**: State exactly what went wrong
   - Good: `Error: Task 999 not found.`
   - Bad: `Error: Invalid operation.`

2. **Specificity**: Include relevant details (e.g., task ID, field name)
   - Good: `Error: Title cannot be empty.`
   - Bad: `Error: Validation failed.`

3. **Tone**: Professional but friendly, avoid technical jargon
   - Good: `Error: Please provide a task title.`
   - Bad: `Error: NullPointerException in title field.`

4. **Actionability**: Suggest what user should do (when helpful)
   - Good: `Error: Task 5 not found. Use 'list' to see all tasks.`
   - Optional for simple errors: `Error: Title cannot be empty.` (obvious fix)

5. **No stack traces**: Suppress technical details in user-facing output
   - Catch exceptions at UI layer
   - Display friendly message, suppress traceback

**Error Categories** (from spec edge cases and FR requirements):

| Error Scenario | Error Message |
|----------------|---------------|
| Task ID not found | `Error: Task [id] not found.` |
| Empty title on add | `Error: Title cannot be empty.` |
| Empty title on update | `Error: Title cannot be empty.` |
| Invalid command | `Error: Unknown command '[command]'. Type 'help' for available commands.` |
| Invalid task ID format | `Error: Task ID must be a number.` |

**Success Message Format**:
- `Task [id] added successfully.`
- `Task [id] updated successfully.`
- `Task [id] deleted successfully.`
- `Task [id] marked as complete.`
- `Task [id] marked as incomplete.`

**Rationale**:
- FR-012: "System MUST display clear, user-friendly error messages for all invalid operations"
- FR-013: "System MUST display confirmation messages for all successful operations"
- SC-006: "100% of invalid operations display helpful error messages without crashing"
- User experience: Clear messages reduce frustration and support self-service

**Alternatives Considered**:
1. **Terse messages**: "Not found" → too vague
2. **Technical details**: Stack traces → scary for users
3. **Verbose explanations**: Multi-line help text → clutters console

**Citation**: FR-012, FR-013, SC-006 from feature specification.

## Summary of Decisions

| Research Task | Decision | Rationale |
|---------------|----------|-----------|
| Console I/O Pattern | `input()` with command loop, exception handling at UI | Cross-platform, simple, testable, no dependencies |
| Task ID Strategy | Auto-increment integer from 1, never reused | Per spec assumptions, user-friendly, deterministic |
| Storage Structure | Dictionary `{id: Task}` | O(1) lookup, ordered iteration, built-in, efficient |
| Testing Approach | Mock `input()`/`print()` with pytest, 3-layer tests | Automated, repeatable, fast, traceable to spec |
| Error Messages | Structured format: `Error: [problem]. [guidance]` | Clear, specific, actionable, meets FR-012/FR-013 |

## Edge Case Resolutions

From spec.md edge cases section:

1. **Long titles (1000+ characters)**:
   - **Decision**: Accept any length title (no artificial limit)
   - **Rationale**: Python strings handle arbitrary length; display may wrap (acceptable for console)
   - **Edge case test**: Add task with 1000-char title, verify storage and display

2. **Special characters/emojis**:
   - **Decision**: Full UTF-8 support (Python 3 default)
   - **Rationale**: Spec assumption: "Default character encoding is UTF-8"
   - **Edge case test**: Add task with emoji (e.g., "✅ Task"), verify round-trip

3. **Invalid input types (non-numeric ID)**:
   - **Decision**: Validate and display error: `Error: Task ID must be a number.`
   - **Rationale**: FR-014 (handle invalid IDs gracefully), FR-012 (clear error messages)
   - **Edge case test**: Call update/delete with "abc" ID, verify error message

4. **Empty task list**:
   - **Decision**: Display: `No tasks found.`
   - **Rationale**: User-friendly feedback (better than blank output)
   - **Edge case test**: View tasks when list is empty, verify message

5. **Repeated operations (same task)**:
   - **Decision**: Idempotent behavior (same result on repeat)
   - **Example**: Toggle task 1 twice → incomplete → complete → incomplete
   - **Rationale**: FR-009 (toggle status), predictable behavior
   - **Edge case test**: Toggle same task multiple times, verify state transitions

6. **Task ID reuse**:
   - **Decision**: Never reuse IDs (monotonic increment)
   - **Rationale**: Spec assumption: "Task IDs are never reused even after deletion"
   - **Edge case test**: Add 3 tasks, delete task 2, add new task → ID should be 4 (not 2)

## Research Citations

All decisions are based on:
1. Feature specification (`specs/001-todo-basic/spec.md`): Functional requirements (FR-001 to FR-015), assumptions, success criteria, edge cases
2. Python 3 documentation: Standard library features (`input()`, `dict`, UTF-8 strings)
3. pytest documentation: Testing framework (test dependency, not production dependency)

No external research sources were required; all decisions derived from spec requirements and Python standard library capabilities.

## Next Phase

Research complete. Proceed to Phase 1 (Foundation) to generate:
- `data-model.md` (Task entity definition)
- `contracts/console-interface.md` (command specifications)
- `quickstart.md` (user guide)
