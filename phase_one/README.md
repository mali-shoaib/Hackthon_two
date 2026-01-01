# Todo Manager - Basic Level

A simple, console-based Python application for managing your tasks.

## Features

- **Add Tasks**: Create tasks with a title and optional description
- **View Tasks**: See all your tasks with their completion status
- **Mark Complete**: Toggle tasks between complete (✔) and incomplete (✖)
- **Update Tasks**: Edit task titles and descriptions
- **Delete Tasks**: Remove tasks you no longer need

## Requirements

- Python 3.11 or higher
- pytest (for running tests)

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd todo_phase1_s
   ```

2. Create and activate a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the application:
```bash
python src/main.py
```

### Available Commands

- `add <title> [description]` - Add a new task
- `list` or `view` - View all tasks
- `toggle <id>` - Toggle task completion status
- `complete <id>` - Mark task as complete
- `incomplete <id>` - Mark task as incomplete
- `update <id> title <new_title>` - Update task title
- `update <id> description <new_desc>` - Update task description
- `update <id> title <title> description <desc>` - Update both fields
- `delete <id>` - Delete a task
- `help` - Show available commands
- `quit` or `exit` - Exit the application

### Example Session

```
Welcome to Todo Manager!
Type 'help' for available commands.

todo> add Buy groceries Milk, eggs, bread
Task 1 added successfully.

todo> add Call dentist
Task 2 added successfully.

todo> list
[1] ✖ Buy groceries - Milk, eggs, bread
[2] ✖ Call dentist -

todo> complete 1
Task 1 marked as complete.

todo> list
[1] ✔ Buy groceries - Milk, eggs, bread
[2] ✖ Call dentist -

todo> quit
Goodbye!
```

## Running Tests

Run the full test suite:
```bash
pytest tests/
```

Run specific test categories:
```bash
pytest tests/unit/          # Unit tests
pytest tests/integration/   # Integration tests
pytest tests/acceptance/    # Acceptance tests
```

## Architecture

The application follows a layered architecture:

- **Domain Layer** (`src/domain/`): Business entities (Task)
- **Storage Layer** (`src/storage/`): In-memory data persistence (TaskRepository)
- **Command Layer** (`src/commands/`): Application logic (AddTask, ViewTasks, etc.)
- **UI Layer** (`src/ui/`): Console interface and formatting

## Project Structure

```
todo_phase1_s/
├── src/
│   ├── domain/          # Task entity
│   ├── storage/         # TaskRepository
│   ├── commands/        # Command classes
│   ├── ui/              # Console UI
│   └── main.py          # Application entry point
├── tests/
│   ├── unit/            # Unit tests
│   ├── integration/     # Integration tests
│   └── acceptance/      # Acceptance tests
├── specs/               # Feature specifications
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Design Documents

For detailed design documentation, see:
- [Feature Specification](specs/001-todo-basic/spec.md)
- [Implementation Plan](specs/001-todo-basic/plan.md)
- [Data Model](specs/001-todo-basic/data-model.md)
- [Quickstart Guide](specs/001-todo-basic/quickstart.md)

## Notes

- **In-memory storage**: Tasks are stored in memory and lost when you quit
- **Single session**: No persistence between application runs
- **UTF-8 support**: Full support for international characters and emojis
- **Cross-platform**: Works on Windows, macOS, and Linux

## License

This is a learning project demonstrating spec-driven development principles.

## Version

**Version**: 1.0.0 (Basic Level - Core Essentials)
**Date**: 2025-12-30
