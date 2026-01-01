"""ViewTasksCommand - Command for viewing all tasks."""

from typing import Dict, Any
from src.storage.task_repository import TaskRepository
from src.ui.formatter import format_task_list_detailed


class ViewTasksCommand:
    """Command to view all tasks in the repository.

    Handles:
    - Retrieving all tasks from repository
    - Formatting task list for display
    - Handling empty task list case
    """

    def __init__(self, repository: TaskRepository):
        """Initialize the command with a repository.

        Args:
            repository: TaskRepository instance for retrieving tasks
        """
        self.repository = repository

    def execute(self) -> Dict[str, Any]:
        """Execute the view tasks command.

        Returns:
            Dictionary with:
            - success (bool): Always True for view operation
            - output (str): Formatted task list or "No tasks found."

        Example:
            result = command.execute()
            # {"success": True, "output": "[1] ✖ Buy groceries - Milk, eggs\\n..."}
        """
        # Get all tasks from repository
        tasks = self.repository.get_all()

        # Format for display with due dates, priorities, and tags
        output = format_task_list_detailed(tasks)

        return {
            "success": True,
            "output": output
        }
