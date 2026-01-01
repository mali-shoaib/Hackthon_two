"""UpdateTaskCommand - Command for updating existing tasks."""

from typing import Dict, Any, Optional, List
from src.storage.task_repository import TaskRepository
from src.ui.validators import parse_priority, validate_tag_format, validate_due_date, validate_recurrence
from src.domain.priority import Priority


class UpdateTaskCommand:
    """Command to update an existing task in the repository.

    Handles:
    - Task updates for title, description, and priority
    - Task existence validation
    - Priority validation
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
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None,
        priority: Optional[str] = None,
        add_tags: Optional[List[str]] = None,
        remove_tags: Optional[List[str]] = None,
        due_date: Optional[str] = None,
        recurrence: Optional[str] = None
    ) -> Dict[str, Any]:
        """Execute the update task command (T020 - extended).

        Args:
            task_id: ID of the task to update (required)
            title: New title (optional, None means no change)
            description: New description (optional, None means no change)
            priority: New priority as string (optional, None means no change)
            add_tags: Tags to add (optional, None means no tags to add)
            remove_tags: Tags to remove (optional, None means no tags to remove)
            due_date: New due date in YYYY-MM-DD or "none" to clear (optional, None means no change)
            recurrence: New recurrence pattern or "none" to clear (optional, None means no change)

        Returns:
            Dictionary with:
            - success (bool): True if task updated, False if error
            - message (str): Success or error message

        Example:
            result = command.execute(1, priority="high", add_tags=["urgent"])
            # {"success": True, "message": "Task 1 updated successfully."}
        """
        try:
            # Validate priority if provided
            priority_enum = None
            if priority is not None:
                priority_enum = parse_priority(priority)
                if priority_enum is None:
                    return {
                        "success": False,
                        "message": "Error: Invalid priority. Choose from: High, Medium, Low"
                    }

            # Validate due_date if provided
            validated_due_date = None
            if due_date is not None:
                if due_date.lower() == "none":
                    validated_due_date = ""  # Empty string clears due date
                else:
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
            if recurrence is not None:
                try:
                    validated_recurrence = validate_recurrence(recurrence)
                except ValueError as e:
                    return {
                        "success": False,
                        "message": f"Error: {str(e)}"
                    }

            # Update task in repository (handles validation and existence check)
            self.repository.update(
                task_id=task_id,
                title=title,
                description=description,
                priority=priority_enum,
                due_date=validated_due_date,
                recurrence=validated_recurrence
            )

            # Get the task for tag operations
            task = self.repository.get(task_id)

            # Add tags if provided
            if add_tags:
                for tag in add_tags:
                    try:
                        validated_tag = validate_tag_format(tag)
                        task.add_tag(validated_tag)
                    except ValueError as e:
                        return {
                            "success": False,
                            "message": str(e)
                        }

            # Remove tags if provided
            if remove_tags:
                for tag in remove_tags:
                    # Normalize for case-insensitive removal
                    normalized_tag = tag.lower().strip()
                    task.remove_tag(normalized_tag)

            return {
                "success": True,
                "message": f"Task {task_id} updated successfully."
            }
        except KeyError as e:
            # Task not found error
            return {
                "success": False,
                "message": f"Error: {str(e)}"
            }
        except ValueError as e:
            # Validation error (e.g., empty title)
            return {
                "success": False,
                "message": f"Error: {str(e)}"
            }
