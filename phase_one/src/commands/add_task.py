"""AddTaskCommand - Command for adding new tasks."""

from typing import Dict, Any, List
from src.storage.task_repository import TaskRepository
from src.ui.formatter import format_task_added
from src.ui.validators import parse_priority, validate_tag_format, validate_due_date, validate_recurrence
from src.domain.priority import Priority


class AddTaskCommand:
    """Command to add a new task to the repository.

    Handles:
    - Task creation with title and optional description
    - Title validation (delegates to Task entity)
    - Success/error response formatting
    """

    def __init__(self, repository: TaskRepository):
        """Initialize the command with a repository.

        Args:
            repository: TaskRepository instance for storing tasks
        """
        self.repository = repository

    def execute(
        self,
        title: str,
        description: str = "",
        priority: str = "medium",
        tags: List[str] = None,
        due_date: str = "",
        recurrence: str = ""
    ) -> Dict[str, Any]:
        """Execute the add task command (T019 - extended).

        Args:
            title: Task title (required, non-empty)
            description: Task description (optional, defaults to empty string)
            priority: Task priority as string (optional, defaults to "medium")
            tags: List of tag strings (optional, defaults to empty list)
            due_date: Due date in YYYY-MM-DD format (optional, empty string means None)
            recurrence: Recurrence pattern (daily/weekly/monthly, empty string means None)

        Returns:
            Dictionary with:
            - success (bool): True if task added, False if error
            - task_id (int): ID of created task (only if success=True)
            - message (str): Success or error message

        Example:
            result = command.execute("Buy groceries", "Milk, eggs", "high", ["shopping", "urgent"])
            # {"success": True, "task_id": 1, "message": "Task 1 added successfully."}
        """
        try:
            # Validate and convert priority string to Priority enum
            priority_enum = parse_priority(priority)
            if priority_enum is None:
                return {
                    "success": False,
                    "message": "Error: Invalid priority. Choose from: High, Medium, Low"
                }

            # Validate and normalize tags
            validated_tags = set()
            if tags:
                for tag in tags:
                    try:
                        normalized_tag = validate_tag_format(tag)
                        validated_tags.add(normalized_tag)
                    except ValueError as e:
                        return {
                            "success": False,
                            "message": str(e)
                        }

            # Validate due_date if provided
            validated_due_date = None
            if due_date:
                try:
                    validate_due_date(due_date)
                    validated_due_date = due_date
                except ValueError as e:
                    return {
                        "success": False,
                        "message": f"Error: {str(e)}"
                    }

            # Validate recurrence if provided
            validated_recurrence = None
            if recurrence:
                try:
                    validated_recurrence = validate_recurrence(recurrence)
                except ValueError as e:
                    return {
                        "success": False,
                        "message": f"Error: {str(e)}"
                    }

            # Add task to repository (handles validation)
            task = self.repository.add(
                title,
                description,
                priority=priority_enum,
                tags=validated_tags if validated_tags else None,
                due_date=validated_due_date,
                recurrence=validated_recurrence
            )

            return {
                "success": True,
                "task_id": task.id,
                "message": format_task_added(task.id)
            }
        except ValueError as e:
            # Title validation error from Task entity
            return {
                "success": False,
                "message": f"Error: {str(e)}"
            }
