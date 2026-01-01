"""Console UI formatter - Output formatting for tasks and messages."""

from typing import List
from src.domain.task import Task


def format_task_list(tasks: List[Task]) -> str:
    """Format a list of tasks for console display.

    Args:
        tasks: List of Task objects to format

    Returns:
        Formatted string with one task per line, or "No tasks found." if empty

    Format per FR-006:
        [ID] STATUS Title - Description
        STATUS: ✔ for complete, ✖ for incomplete
    """
    if not tasks:
        return "No tasks found."

    lines = []
    for task in tasks:
        # Use Task's __str__ method which already formats correctly
        lines.append(str(task))

    return "\n".join(lines)


def format_task_list_detailed(tasks: List[Task]) -> str:
    """Format a list of tasks with priority and tags for console display.

    Args:
        tasks: List of Task objects to format

    Returns:
        Formatted string with one task per line, or "No tasks found." if empty

    Format with priority and tags:
        [ID] [STATUS] [PRIORITY] Title #tags - Description
        STATUS: ✔ for complete, [ ] for incomplete
        PRIORITY: [HIG], [MED], [LOW]
        Tags: #tag1 #tag2 (sorted, lowercase)
    """
    if not tasks:
        return "No tasks found."

    lines = []
    for task in tasks:
        # Use Task's format_detailed() method for priority and tags
        lines.append(task.format_detailed())

    return "\n".join(lines)


def format_message(message: str, is_error: bool = False) -> str:
    """Format a message for console display.

    Args:
        message: The message text
        is_error: If True, format as error message (default False)

    Returns:
        Formatted message string

    Error format per FR-012: "Error: <specific problem>."
    Success format per FR-013: "Task <id> <action> successfully."
    """
    if is_error and not message.startswith("Error:"):
        return f"Error: {message}"
    return message


def format_task_added(task_id: int) -> str:
    """Format success message for task added.

    Args:
        task_id: The ID of the added task

    Returns:
        Success message per FR-013
    """
    return f"Task {task_id} added successfully."


def format_task_updated(task_id: int) -> str:
    """Format success message for task updated.

    Args:
        task_id: The ID of the updated task

    Returns:
        Success message per FR-013
    """
    return f"Task {task_id} updated successfully."


def format_task_deleted(task_id: int) -> str:
    """Format success message for task deleted.

    Args:
        task_id: The ID of the deleted task

    Returns:
        Success message per FR-013
    """
    return f"Task {task_id} deleted successfully."


def format_task_completed(task_id: int) -> str:
    """Format success message for task marked complete.

    Args:
        task_id: The ID of the completed task

    Returns:
        Success message per FR-013
    """
    return f"Task {task_id} marked as complete."


def format_task_incompleted(task_id: int) -> str:
    """Format success message for task marked incomplete.

    Args:
        task_id: The ID of the incompleted task

    Returns:
        Success message per FR-013
    """
    return f"Task {task_id} marked as incomplete."


def format_error_task_not_found(task_id: int) -> str:
    """Format error message for task not found.

    Args:
        task_id: The ID that was not found

    Returns:
        Error message per FR-012
    """
    return f"Error: Task {task_id} not found."


def format_error_title_empty() -> str:
    """Format error message for empty title.

    Returns:
        Error message per FR-012
    """
    return "Error: Title cannot be empty."


def format_error_invalid_id() -> str:
    """Format error message for invalid task ID format.

    Returns:
        Error message per FR-012
    """
    return "Error: Task ID must be a number."


def format_error_unknown_command(command: str) -> str:
    """Format error message for unknown command.

    Args:
        command: The unknown command entered

    Returns:
        Error message with guidance per FR-012
    """
    return f"Error: Unknown command '{command}'. Type 'help' for available commands."
