# Implementation Plan: Todo App Organization & Usability Enhancements

**Branch**: `002-todo-organization` | **Date**: 2025-12-30 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/002-todo-organization/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

This plan implements organizational and usability enhancements for the Todo console application, adding priorities (High/Medium/Low), tags (flexible categorization), and discovery features (search, filter, sort). The technical approach extends the existing Task domain model with priority and tags attributes, adds service layer methods for search/filter/sort operations, and enhances the console UI with structured display formatting. The architecture maintains the existing layered structure (domain → storage → commands → UI) to ensure modularity and extensibility for future advanced features.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: pytest (testing framework), standard library only (no external dependencies for core features)
**Storage**: In-memory list-based storage (TaskRepository pattern already established in 001-todo-basic)
**Testing**: pytest with unit, integration, and acceptance test layers
**Target Platform**: Cross-platform console application (Windows, Linux, macOS)
**Project Type**: Single project (console application with layered architecture)
**Performance Goals**: Instant response (<100ms) for all operations with up to 100 tasks
**Constraints**:
- No persistent storage (in-memory only per phase requirement)
- No external dependencies beyond pytest
- Console-only interface (no GUI)
- Backward compatibility with all 001-todo-basic features required
**Scale/Scope**: Designed for single-user, single-session use with up to 100 tasks typical, 1000 tasks maximum

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Status**: Constitution file is template-only (not project-specific). Using general best practices:

### Inferred Principles from Existing Codebase (001-todo-basic)

1. **Layered Architecture**: ✅ PASS
   - Current structure: domain/ → storage/ → commands/ → ui/
   - This feature maintains the same layering
   - No violations

2. **Test-First Development**: ⚠️ TO BE ENFORCED
   - 001-todo-basic has test structure (unit/, integration/, acceptance/)
   - This feature must follow TDD: tests → approval → red → green → refactor
   - Validate during implementation phase

3. **Single Responsibility**: ✅ PASS
   - Task model handles domain logic only
   - TaskRepository handles storage only
   - Commands handle use case orchestration only
   - UI handles presentation only
   - This feature extends each layer independently

4. **No External Dependencies (for core features)**: ✅ PASS
   - Current: pytest only (dev dependency)
   - This feature: no new external dependencies
   - All features use Python standard library

5. **Console-First Interface**: ✅ PASS
   - stdin/stdout for I/O
   - Clear text-based menus
   - This feature enhances console UI without changing interface paradigm

**Violations**: None

**Re-check Required**: After Phase 1 design artifacts (data-model.md, contracts/)

## Project Structure

### Documentation (this feature)

```text
specs/002-todo-organization/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
│   └── task-service-api.md
├── checklists/
│   └── requirements.md  # Quality validation (already created)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── domain/
│   ├── __init__.py
│   ├── task.py          # EXTEND: Add priority, tags, created_at
│   └── priority.py      # NEW: Priority enum (High, Medium, Low)
├── storage/
│   ├── __init__.py
│   └── task_repository.py  # EXTEND: Add search, filter, sort methods
├── commands/
│   ├── __init__.py
│   ├── add_task.py      # EXTEND: Accept priority and tags
│   ├── update_task.py   # EXTEND: Update priority and tags
│   ├── view_tasks.py    # EXTEND: Support filters and sorting
│   ├── search_tasks.py  # NEW: Search by keyword
│   ├── filter_tasks.py  # NEW: Filter by priority/tags/status
│   └── sort_tasks.py    # NEW: Sort by priority/date
├── ui/
│   ├── __init__.py
│   ├── console.py       # EXTEND: New menu options
│   ├── formatter.py     # EXTEND: Format priority/tags display
│   └── validators.py    # NEW: Input validation for priority/tags
├── main.py              # EXTEND: Wire up new commands
└── __init__.py

tests/
├── unit/
│   ├── test_task.py     # EXTEND: Test priority/tags
│   ├── test_priority.py # NEW: Test priority enum
│   ├── test_repository.py  # EXTEND: Test search/filter/sort
│   └── test_validators.py  # NEW: Test input validation
├── integration/
│   ├── test_task_commands.py  # EXTEND: Test enhanced commands
│   └── test_search_filter.py  # NEW: Test search/filter integration
└── acceptance/
    └── test_organization_features.py  # NEW: End-to-end user scenarios
```

**Structure Decision**: Using **Option 1: Single project** structure. The todo app is a standalone console application with clear separation of concerns through packages (domain, storage, commands, ui). This maintains consistency with 001-todo-basic and provides excellent modularity for testing and future extension.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

*No violations - this section is not applicable.*

## Architecture Overview

### Layer Responsibilities

**Domain Layer** (`src/domain/`)
- Task entity: Immutable business rules, value objects
- Priority enum: Valid priority levels (High, Medium, Low)
- No dependencies on other layers

**Storage Layer** (`src/storage/`)
- TaskRepository: In-memory storage with CRUD + search/filter/sort
- Single source of truth for task data
- Depends only on domain layer

**Command Layer** (`src/commands/`)
- Use case orchestration: coordinate domain + storage + validation
- Each command handles one user intention
- Depends on domain and storage layers

**UI Layer** (`src/ui/`)
- Console I/O: menu rendering, input capture, output formatting
- Validators: input validation before passing to commands
- Formatters: display tasks with priority/tags in readable format
- Depends on commands layer

### Data Flow

```text
User Input (console)
    ↓
UI Layer (validation + menu)
    ↓
Command Layer (orchestration)
    ↓
Storage Layer (repository)
    ↓
Domain Layer (entities + business logic)
```

### Key Design Decisions

| Decision Area | Options Considered | Chosen Option | Rationale |
|---------------|-------------------|---------------|-----------|
| Priority Storage | 1. String with validation<br>2. Enum class<br>3. Integer codes | **Enum class (Priority)** | Type safety, IDE support, clear domain concept, easier testing |
| Tags Storage | 1. Comma-separated string<br>2. Set of strings<br>3. List of strings | **Set of strings** | Automatic deduplication, efficient membership testing, order not important |
| Filter Logic | 1. Chainable filters (builder)<br>2. Single filter function<br>3. Multiple filter methods | **Single filter function with kwargs** | Simpler implementation, easier testing, sufficient for requirements |
| Sort Implementation | 1. Repository method<br>2. UI-layer sorting<br>3. Separate service | **Repository method** | Centralized logic, reusable, testable, consistent with filter pattern |
| Date Tracking | 1. datetime object<br>2. Unix timestamp<br>3. ISO string | **datetime object** | Rich API, timezone-aware option, Pythonic, standard library |
| Tag Validation | 1. Regex pattern<br>2. Character whitelist<br>3. No validation | **Character whitelist (alphanumeric + hyphen)** | Clear rules, user-friendly errors, prevents console formatting issues |

## Phase 0: Research & Unknowns

### Research Questions

1. **Console Display Patterns**
   - How to format priorities for maximum readability?
   - What visual indicators work best for tags?
   - How to display filter state clearly?

2. **Data Modeling Best Practices**
   - Should priority be mutable or immutable?
   - How to handle tag case-sensitivity efficiently?
   - Best practice for default values (priority)?

3. **Search Algorithm**
   - Case-insensitive substring matching approach?
   - Performance implications for 100-1000 tasks?

4. **Python Standard Library**
   - Available tools for date/time handling (datetime module)
   - Enum implementation patterns
   - Set operations for tag filtering

### Research Outputs

Research findings will be documented in `research.md` including:
- Decisions made
- Rationale for each choice
- Alternatives considered and rejected
- References (if any external sources consulted)

**Output**: `specs/002-todo-organization/research.md`

## Phase 1: Design Artifacts

### 1. Data Model (`data-model.md`)

Will document:
- **Task** entity extensions:
  - `priority: Priority` (enum: High, Medium, Low, default: Medium)
  - `tags: Set[str]` (case-insensitive, validated format)
  - `created_at: datetime` (auto-set on creation)
- **Priority** enum specification
- Validation rules for all new attributes
- State transitions (if any)
- Relationships and constraints

### 2. API Contracts (`contracts/task-service-api.md`)

Will define interface for:
- **TaskRepository methods**:
  - `search(keyword: str) -> List[Task]`
  - `filter_by_priority(priority: Priority) -> List[Task]`
  - `filter_by_tag(tag: str) -> List[Task]`
  - `filter_by_status(is_complete: bool) -> List[Task]`
  - `filter_tasks(priority=None, tag=None, is_complete=None) -> List[Task]`
  - `sort_tasks(tasks: List[Task], by: str, descending: bool) -> List[Task]`

- **Command interfaces**:
  - Input parameters
  - Return values
  - Error conditions
  - Validation rules

### 3. Quickstart Guide (`quickstart.md`)

Will provide:
- Feature overview
- User workflow examples
- Command examples
- Expected outputs

### 4. Agent Context Update

Will run: `.specify/scripts/powershell/update-agent-context.ps1 -AgentType claude`

Updates: Project-specific context with new architecture details

## Implementation Phases (for `/sp.tasks`)

*Note: Detailed tasks will be generated by `/sp.tasks` command. This section provides high-level guidance.*

### Phase A: Foundation (P1 - Core Data Model)

**Objective**: Extend Task entity with priority and tags

**Key Changes**:
- Add Priority enum to `src/domain/priority.py`
- Extend Task class with priority, tags, created_at
- Update TaskRepository to handle new attributes
- Maintain backward compatibility (default priority=Medium, empty tags)

**Validation**:
- All existing tests still pass
- New unit tests for priority/tags pass
- Task creation with/without priority/tags works

### Phase B: Search & Filter (P2 - Discovery Features)

**Objective**: Enable users to find tasks

**Key Changes**:
- Implement search in TaskRepository
- Implement filter methods (priority, tag, status, combined)
- Add search_tasks and filter_tasks commands
- Wire up UI menu options

**Validation**:
- Search finds correct tasks (case-insensitive, substring)
- Filters return correct subsets
- Combining filters works (AND logic)
- Empty results handled gracefully

### Phase C: Sort & Display (P3 - UX Enhancements)

**Objective**: Organize and visualize tasks effectively

**Key Changes**:
- Implement sort methods (priority, date)
- Enhance formatter for priority/tags display
- Add input validators for priority/tags
- Update all UI displays to show new attributes

**Validation**:
- Sort orders are correct (High>Medium>Low, newest>oldest)
- Display is readable and structured
- Invalid inputs rejected with clear messages
- Visual indicators ([ ], [✔]) still work

### Phase D: Integration & Acceptance (Final)

**Objective**: End-to-end feature validation

**Key Changes**:
- Integration tests for all new commands
- Acceptance tests for all user stories (P1-P3)
- Performance validation (100 tasks)
- Edge case handling

**Validation**:
- All 14 success criteria met
- All 9 user stories pass acceptance tests
- All 10 edge cases handled correctly
- No regression in basic features

## Testing Strategy

### Test Pyramid

```text
         /\
        /  \  Acceptance (E2E user scenarios)
       /____\
      /      \  Integration (command workflows)
     /________\
    /          \  Unit (domain, repository, validators)
   /____________\
```

### Test Coverage Requirements

1. **Unit Tests** (fastest, most granular)
   - Priority enum: all values, validation
   - Task entity: priority/tags/created_at behavior
   - Repository: search/filter/sort logic
   - Validators: priority/tag input validation
   - Target: 100% coverage of business logic

2. **Integration Tests** (workflows)
   - Add task with priority and tags
   - Update task priority/tags
   - Search + filter combinations
   - Sort after filter
   - Target: All command interactions

3. **Acceptance Tests** (user perspective)
   - Each of 9 user stories → 1 test scenario
   - Each edge case → 1 test
   - Target: All functional requirements validated

### Validation Approach

**Functional Validation** (per FR-001 through FR-036):
- FR-001 to FR-007: Priority management tests
- FR-008 to FR-015: Tag management tests
- FR-016 to FR-020: Search functionality tests
- FR-021 to FR-027: Filter functionality tests
- FR-028 to FR-031: Sort functionality tests
- FR-032 to FR-036: Display & usability tests

**Console UX Validation**:
- Menu readability and consistency
- Status indicators display correctly (`[ ]`, `[✔]`)
- Priority display format (e.g., `[HIGH]`, `[MED]`, `[LOW]`)
- Tag display format (e.g., `#work #urgent`)
- Invalid input handled with helpful errors

**Edge Cases** (from spec.md):
- Empty task list: filters/search/sort return empty with message
- No matches: clear "no results" message
- Invalid priority: error with valid options listed
- Invalid tag format: error with format requirements
- Special characters in tags: validation rejects
- Case sensitivity: tags normalized to lowercase
- Duplicate tags: set automatically deduplicates
- Very long strings: truncation or wrapping
- Multiple filters: AND logic applies correctly
- Update with invalid data: rejected, original preserved

## Success Criteria Validation

*Mapped to spec.md Success Criteria SC-001 through SC-014*

### Measurable Outcomes (SC-001 to SC-010)

- **SC-001**: Create task with priority and tags in single operation
  - Test: Add task command accepts `--priority` and `--tags` flags
  - Validation: Task created with all attributes in one step

- **SC-002**: Filter by any combination (priority + tag + status)
  - Test: Apply multiple filters simultaneously
  - Validation: Only tasks matching all criteria shown

- **SC-003**: Search completes in <5 seconds
  - Test: Measure search execution time with 100 tasks
  - Validation: All searches complete in <100ms (well under 5s)

- **SC-004**: Readable, structured display
  - Test: Visual inspection of formatted output
  - Validation: All attributes visible, consistent formatting

- **SC-005**: Error feedback within 1 second
  - Test: Trigger validation errors, measure response time
  - Validation: Immediate error messages (<100ms)

- **SC-006**: 100% backward compatibility
  - Test: Run all 001-todo-basic tests
  - Validation: All existing tests pass without modification

- **SC-007**: Organize 50+ tasks effectively
  - Test: Load test data with 50-100 tasks
  - Validation: All features (search, filter, sort) work correctly

- **SC-008**: Clear, actionable error messages
  - Test: Review all validation error messages
  - Validation: Each error explains what's wrong and how to fix

- **SC-009**: Consistent display across views
  - Test: Compare display format in list/filtered/sorted/searched views
  - Validation: Format identical in all contexts

- **SC-010**: No data loss when switching organization methods
  - Test: Add priority, switch to tag view, switch to search, verify all data intact
  - Validation: All attributes preserved regardless of view

### Non-Functional Outcomes (SC-011 to SC-014)

- **SC-011**: Responsive with 100 items
  - Test: Load 100 tasks, measure all operation latencies
  - Validation: All operations <100ms

- **SC-012**: In-memory constraints
  - Test: Verify no file I/O or database calls
  - Validation: Only in-memory data structures used

- **SC-013**: Modular and extensible
  - Test: Code review for coupling, dependency analysis
  - Validation: Clean layer separation, easy to extend

- **SC-014**: Usable without external docs
  - Test: User testing with no documentation
  - Validation: Menus and errors provide sufficient guidance

## Risks & Mitigations

| Risk | Impact | Probability | Mitigation |
|------|--------|-------------|------------|
| Tag input UX too complex | Medium | Low | Use simple comma-separated input, clear examples |
| Performance with 1000+ tasks | Low | Low | Optimize only if needed, O(n) is acceptable for 1000 items |
| Display formatting breaks on narrow terminals | Low | Medium | Test on 80-column terminal, use responsive formatting |
| Backward compatibility broken | High | Low | Run full 001-todo-basic test suite on every change |
| Case-insensitive tag matching confuses users | Low | Low | Document behavior clearly, show normalized tags in display |

## Dependencies

**From 001-todo-basic** (must be complete):
- Task entity with id, title, description, is_complete ✅
- TaskRepository with CRUD operations ✅
- Console UI with menu system ✅
- Test infrastructure (unit/integration/acceptance) ✅
- Unique ID generation ✅

**No External Dependencies**: This feature uses Python standard library only

## Deliverables Checklist

From `/sp.plan` command (this execution):
- [x] plan.md (this file)
- [ ] research.md (Phase 0 output)
- [ ] data-model.md (Phase 1 output)
- [ ] contracts/task-service-api.md (Phase 1 output)
- [ ] quickstart.md (Phase 1 output)
- [ ] Agent context updated

From `/sp.tasks` command (next phase):
- [ ] tasks.md with detailed implementation tasks

From `/sp.implement` command (execution phase):
- [ ] Updated src/ files
- [ ] New test files
- [ ] All tests passing
- [ ] Console demo working

## Next Steps

1. ✅ **Complete**: `/sp.plan` execution
2. ⏭️ **Next**: Review this plan, then run `/sp.tasks` to generate detailed task breakdown
3. **After tasks**: Review and approve tasks.md
4. **Implementation**: Run `/sp.implement` to execute tasks in red-green-refactor cycles
5. **Validation**: Run full test suite and demo console application
6. **Documentation**: Update README with new feature examples

---

**Plan Status**: ✅ Complete and ready for review
**Branch**: `002-todo-organization`
**Next Command**: `/sp.tasks` (to generate implementation task list)
