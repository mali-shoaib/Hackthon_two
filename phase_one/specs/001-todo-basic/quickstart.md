# Quickstart Guide: Todo Manager (Basic Level)

**Version**: 1.0.0 (Basic Level)
**Date**: 2025-12-30
**Audience**: End users

## What is Todo Manager?

Todo Manager is a simple, console-based application for tracking your tasks. Add tasks with titles and descriptions, mark them complete when done, update details as needed, and delete tasks when they're no longer relevant. All tasks are stored in memory during your session.

## System Requirements

- **Python**: Version 3.11 or higher
- **Operating System**: Windows, macOS, or Linux
- **Terminal**: Any console/terminal application

## Installation

1. **Download the application**:
   ```bash
   # Clone or download the repository
   git clone <repository-url>
   cd todo_phase1_s
   ```

2. **Verify Python version**:
   ```bash
   python --version
   # Should show Python 3.11 or higher
   ```

3. **No dependencies to install**:
   - The application uses only Python's standard library
   - No `pip install` required for basic usage

## Running the Application

**Start the application**:
```bash
python src/main.py
```

**You should see**:
```
Welcome to Todo Manager!
Type 'help' for available commands.

todo>
```

The `todo>` prompt means the application is ready for your commands.

## Quick Tour (5 Minutes)

Follow this step-by-step tutorial to learn all five core features.

### Step 1: Add Your First Task

**Command**: `add <title> [description]`

**Try it**:
```
todo> add Buy groceries Milk, eggs, bread
Task 1 added successfully.
```

**What happened**:
- Created a task with title "Buy groceries" and description "Milk, eggs, bread"
- Assigned task ID 1 automatically
- Task status is "incomplete" by default

**Add another task** (without description):
```
todo> add Call dentist
Task 2 added successfully.
```

### Step 2: View Your Tasks

**Command**: `list` (or `view`)

**Try it**:
```
todo> list
[1] ✖ Buy groceries - Milk, eggs, bread
[2] ✖ Call dentist -
```

**What you see**:
- `[1]`, `[2]`: Task IDs
- `✖`: Incomplete status (checkmark ✔ means complete)
- Task title and description (separated by ` - `)

### Step 3: Mark a Task Complete

**Command**: `toggle <id>` or `complete <id>`

**Try it**:
```
todo> complete 1
Task 1 marked as complete.

todo> list
[1] ✔ Buy groceries - Milk, eggs, bread
[2] ✖ Call dentist -
```

**What happened**:
- Task 1 status changed from ✖ (incomplete) to ✔ (complete)
- Toggle status back: `toggle 1` switches ✔ back to ✖

### Step 4: Update Task Details

**Command**: `update <id> title <new_title>` or `update <id> description <new_desc>`

**Try it**:
```
todo> update 2 description Schedule for 3pm
Task 2 updated successfully.

todo> list
[1] ✔ Buy groceries - Milk, eggs, bread
[2] ✖ Call dentist - Schedule for 3pm
```

**Update both at once**:
```
todo> update 1 title Buy organic groceries description Almonds, kale, quinoa
Task 1 updated successfully.
```

### Step 5: Delete a Task

**Command**: `delete <id>`

**Try it**:
```
todo> delete 1
Task 1 deleted successfully.

todo> list
[2] ✖ Call dentist - Schedule for 3pm
```

**What happened**:
- Task 1 is permanently removed from the list
- Task ID 1 will never be reused (next new task will be ID 3)

### Step 6: Exit the Application

**Command**: `quit` (or `exit`)

**Try it**:
```
todo> quit
Goodbye!
```

**Important**: All tasks are lost when you quit (in-memory storage only).

## All Available Commands

| Command | Purpose | Example |
|---------|---------|---------|
| `add <title> [description]` | Add a new task | `add Buy milk` |
| `list` or `view` | View all tasks | `list` |
| `update <id> title <title>` | Update task title | `update 1 title New title` |
| `update <id> description <desc>` | Update task description | `update 1 description New desc` |
| `update <id> title <t> description <d>` | Update both fields | `update 1 title T description D` |
| `toggle <id>` | Toggle completion status | `toggle 1` |
| `complete <id>` | Mark task as complete | `complete 1` |
| `incomplete <id>` | Mark task as incomplete | `incomplete 1` |
| `delete <id>` | Delete a task | `delete 1` |
| `help` | Show command list | `help` |
| `quit` or `exit` | Exit application | `quit` |

## Common Workflows

### Daily Task Management

**Morning: Plan your day**
```
todo> add Finish project report
Task 1 added successfully.

todo> add Email team update
Task 2 added successfully.

todo> add Review pull requests
Task 3 added successfully.
```

**Throughout day: Mark tasks complete**
```
todo> complete 2
Task 2 marked as complete.

todo> list
[1] ✖ Finish project report -
[2] ✔ Email team update -
[3] ✖ Review pull requests -
```

**End of day: Review and clean up**
```
todo> delete 2
Task 2 deleted successfully.
```

### Managing Task Details

**Add task with details**
```
todo> add Submit Q4 report Include sales data, analysis, recommendations
Task 1 added successfully.
```

**Update as details change**
```
todo> update 1 description Include sales data, analysis, recommendations, budget forecast
Task 1 updated successfully.
```

**Add more context later**
```
todo> update 1 title Submit Q4 report by Friday
Task 1 updated successfully.
```

### Tracking Progress

**Add multiple tasks**
```
todo> add Task A
todo> add Task B
todo> add Task C
```

**Mark as you complete them**
```
todo> complete 1
todo> complete 3

todo> list
[1] ✔ Task A -
[2] ✖ Task B -
[3] ✔ Task C -
```

**See what's left**: Tasks with ✖ are still pending

## Troubleshooting

### Common Errors

**Error: Title cannot be empty.**
- **Cause**: You tried to add or update a task without a title
- **Fix**: Always provide a title: `add My task title`

**Error: Task 5 not found.**
- **Cause**: You referenced a task ID that doesn't exist
- **Fix**: Use `list` to see valid task IDs, then use the correct ID

**Error: Task ID must be a number.**
- **Cause**: You entered a non-numeric task ID (e.g., `delete abc`)
- **Fix**: Use numeric IDs only: `delete 1`

**Error: Unknown command 'addd'.**
- **Cause**: You misspelled a command
- **Fix**: Type `help` to see valid commands, check spelling

### Tips and Tricks

1. **Use short, memorable titles**: Easier to scan in task list
2. **Add descriptions for context**: Details you'll need later
3. **Review your list regularly**: Use `list` frequently to stay on track
4. **Delete completed tasks**: Keep your list focused on active work
5. **Task IDs never change**: Task 1 stays 1 until you delete it

### Limitations (Basic Level)

- **No persistence**: Tasks are lost when you quit (save elsewhere if needed)
- **Single session**: Can't save and resume later
- **No search**: Use `list` to view all tasks
- **No categories or tags**: All tasks in one flat list
- **No due dates**: Track externally if needed

## Performance Expectations

Based on success criteria (SC-001 to SC-009):

- **Add task**: Instant (under 1 second)
- **View tasks**: Instant (under 1 second)
- **Update task**: Instant (under 1 second)
- **Toggle status**: Immediate visual feedback
- **Delete task**: Task disappears immediately
- **Full workflow** (add → view → toggle → update → delete): Under 30 seconds

**Tested with**: Up to 1000 tasks (all operations remain fast)

## Example Session

Here's a complete example showing all features:

```
Welcome to Todo Manager!
Type 'help' for available commands.

todo> add Buy groceries Milk, eggs, bread
Task 1 added successfully.

todo> add Call dentist Schedule for 3pm
Task 2 added successfully.

todo> add Submit report Q4 analysis
Task 3 added successfully.

todo> list
[1] ✖ Buy groceries - Milk, eggs, bread
[2] ✖ Call dentist - Schedule for 3pm
[3] ✖ Submit report - Q4 analysis

todo> complete 1
Task 1 marked as complete.

todo> update 3 title Submit Q4 report by Friday
Task 3 updated successfully.

todo> list
[1] ✔ Buy groceries - Milk, eggs, bread
[2] ✖ Call dentist - Schedule for 3pm
[3] ✖ Submit Q4 report by Friday - Q4 analysis

todo> delete 1
Task 1 deleted successfully.

todo> list
[2] ✖ Call dentist - Schedule for 3pm
[3] ✖ Submit Q4 report by Friday - Q4 analysis

todo> complete 2
Task 2 marked as complete.

todo> toggle 3
Task 3 marked as complete.

todo> list
[2] ✔ Call dentist - Schedule for 3pm
[3] ✔ Submit Q4 report by Friday - Q4 analysis

todo> quit
Goodbye!
```

## Frequently Asked Questions

**Q: Can I use emojis or special characters in task titles?**
A: Yes! Full UTF-8 support means you can use international characters, emojis, etc.
```
todo> add ✅ Important task Urgent!
Task 1 added successfully.
```

**Q: What happens to my tasks when I quit?**
A: All tasks are lost. This is an in-memory application (no file/database storage). Future versions may add persistence.

**Q: Can I undo a delete?**
A: No, deletions are permanent (within the session). Be sure before deleting.

**Q: Can I change a task ID?**
A: No, task IDs are auto-assigned and never change or reuse. This ensures consistency.

**Q: What's the maximum number of tasks?**
A: Theoretically unlimited (memory-bound). Tested and optimized for up to 1000 tasks.

**Q: Can I add tasks with very long titles or descriptions?**
A: Yes, there's no character limit. Long text may wrap in the console display.

**Q: How do I search for a task?**
A: Use `list` to view all tasks. Search is not available in Basic Level.

## Next Steps

Now that you know the basics, try:
1. **Create your real task list**: Add your actual tasks for today
2. **Practice the workflow**: Add → View → Complete → Delete
3. **Experiment with updates**: Change titles and descriptions as tasks evolve

For questions or issues, refer to the [specification](./spec.md) or [implementation plan](./plan.md).

---

**Version**: 1.0.0 (Basic Level - Core Essentials)
**Last Updated**: 2025-12-30
