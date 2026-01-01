"""Console UI - Command parsing and user interaction."""

from typing import Tuple, Optional, List


def parse_command(input_string: str) -> Tuple[str, List[str]]:
    """Parse user input into command and arguments.

    Args:
        input_string: Raw user input from console

    Returns:
        Tuple of (command, arguments_list)
        - command: Lowercase command name
        - arguments_list: List of argument strings

    Example:
        parse_command("add Buy groceries Milk, eggs")
        → ("add", ["Buy groceries Milk, eggs"])

        parse_command("  LIST  ")
        → ("list", [])

        parse_command("update 1 title New Title")
        → ("update", ["1", "title", "New Title"])
    """
    # Strip leading/trailing whitespace
    input_string = input_string.strip()

    if not input_string:
        return ("", [])

    # Split on first space to separate command from rest
    parts = input_string.split(maxsplit=1)
    command = parts[0].lower()  # Commands are case-insensitive

    # Get arguments (everything after command)
    args = []
    if len(parts) > 1:
        # For simple commands like "add", "delete", keep the rest as-is
        # Parse will be handled by individual command handlers
        args = [parts[1]]

    return (command, args)


def parse_add_command(args_string: str) -> Tuple[str, str, str, List[str], str, str]:
    """Parse arguments for 'add' command (T017 - extended).

    Args:
        args_string: Arguments portion of add command

    Returns:
        Tuple of (title, description, priority, tags, due_date, recurrence)
        Description may be empty if not provided
        Priority defaults to "medium" if not provided
        Tags defaults to empty list if not provided
        due_date defaults to "" if not provided
        recurrence defaults to "" if not provided

    Example:
        parse_add_command("Buy groceries")
        → ("Buy groceries", "", "medium", [], "", "")

        parse_add_command("Buy groceries description Milk, eggs priority high tags shopping,urgent")
        → ("Buy groceries", "Milk, eggs", "high", ["shopping", "urgent"], "", "")

        parse_add_command("Buy groceries due 2025-12-31")
        → ("Buy groceries", "", "medium", [], "2025-12-31", "")

        parse_add_command("Daily_standup recurrence daily due 2025-12-30")
        → ("Daily_standup", "", "medium", [], "2025-12-30", "daily")
    """
    if not args_string:
        return ("", "", "medium", [], "", "")

    # Split into tokens
    tokens = args_string.split()

    if not tokens:
        return ("", "", "medium", [], "", "")

    # First token is always the title
    title = tokens[0]
    description = ""
    priority = "medium"
    tags = []
    due_date = ""
    recurrence = ""

    # Parse remaining tokens for description, priority, tags, due date, and/or recurrence
    i = 1
    while i < len(tokens):
        if tokens[i].lower() == "description" and i + 1 < len(tokens):
            # Collect description until we hit another keyword or end
            description_parts = []
            i += 1
            while i < len(tokens) and tokens[i].lower() not in ["priority", "tags", "due", "recurrence"]:
                description_parts.append(tokens[i])
                i += 1
            description = " ".join(description_parts)
        elif tokens[i].lower() == "priority" and i + 1 < len(tokens):
            # Next token is the priority value
            priority = tokens[i + 1]
            i += 2
        elif tokens[i].lower() == "tags" and i + 1 < len(tokens):
            # Next token contains comma-separated tags
            tags_str = tokens[i + 1]
            # Split by comma and strip whitespace
            tags = [tag.strip() for tag in tags_str.split(",") if tag.strip()]
            i += 2
        elif tokens[i].lower() == "due" and i + 1 < len(tokens):
            # Next token is the due date (YYYY-MM-DD)
            due_date = tokens[i + 1]
            i += 2
        elif tokens[i].lower() == "recurrence" and i + 1 < len(tokens):
            # Next token is the recurrence pattern (daily/weekly/monthly)
            recurrence = tokens[i + 1]
            i += 2
        else:
            # If no keywords, treat remaining as description
            if description == "":
                description_parts = []
                while i < len(tokens) and tokens[i].lower() not in ["description", "priority", "tags", "due", "recurrence"]:
                    description_parts.append(tokens[i])
                    i += 1
                if description_parts:
                    description = " ".join(description_parts)
            else:
                i += 1

    return (title, description, priority, tags, due_date, recurrence)


def parse_task_id(id_string: str) -> Optional[int]:
    """Parse task ID from string.

    Args:
        id_string: String containing task ID

    Returns:
        Task ID as integer, or None if invalid

    Example:
        parse_task_id("1") → 1
        parse_task_id("abc") → None
        parse_task_id("") → None
    """
    try:
        return int(id_string.strip())
    except (ValueError, AttributeError):
        return None


def parse_update_command(args_string: str) -> Tuple[Optional[int], Optional[str], Optional[str], Optional[str], Optional[List[str]], Optional[List[str]], Optional[str], Optional[str]]:
    """Parse arguments for 'update' command (T018 - extended).

    Args:
        args_string: Arguments portion of update command

    Returns:
        Tuple of (task_id, title, description, priority, add_tags, remove_tags, due_date, recurrence)
        - task_id: int or None if invalid
        - title: str or None if not provided
        - description: str or None if not provided
        - priority: str or None if not provided
        - add_tags: List[str] or None if not provided
        - remove_tags: List[str] or None if not provided
        - due_date: str or None if not provided (empty string to clear)
        - recurrence: str or None if not provided

    Example:
        parse_update_command("1 title New Title")
        → (1, "New Title", None, None, None, None, None, None)

        parse_update_command("1 priority high addtags urgent,work")
        → (1, None, None, "high", ["urgent", "work"], None, None, None)

        parse_update_command("1 due 2025-12-31")
        → (1, None, None, None, None, None, "2025-12-31", None)

        parse_update_command("1 recurrence daily")
        → (1, None, None, None, None, None, None, "daily")
    """
    if not args_string:
        return (None, None, None, None, None, None, None, None)

    # Split into tokens
    tokens = args_string.split()

    if not tokens:
        return (None, None, None, None, None, None, None, None)

    # First token should be task ID
    task_id = parse_task_id(tokens[0])
    if task_id is None:
        return (None, None, None, None, None, None, None, None)

    # Parse remaining tokens for title, description, priority, tags, due date, and/or recurrence
    title = None
    description = None
    priority = None
    add_tags = None
    remove_tags = None
    due_date = None
    recurrence = None

    i = 1
    while i < len(tokens):
        if tokens[i].lower() == "title" and i + 1 < len(tokens):
            # Collect title until we hit another keyword or end
            title_parts = []
            i += 1
            while i < len(tokens) and tokens[i].lower() not in ["description", "priority", "addtags", "removetags", "due", "recurrence"]:
                title_parts.append(tokens[i])
                i += 1
            title = " ".join(title_parts)
        elif tokens[i].lower() == "description" and i + 1 < len(tokens):
            # Collect description until we hit another keyword or end
            description_parts = []
            i += 1
            while i < len(tokens) and tokens[i].lower() not in ["priority", "addtags", "removetags", "due", "recurrence"]:
                description_parts.append(tokens[i])
                i += 1
            description = " ".join(description_parts)
        elif tokens[i].lower() == "priority" and i + 1 < len(tokens):
            # Next token is the priority value
            priority = tokens[i + 1]
            i += 2
        elif tokens[i].lower() == "addtags" and i + 1 < len(tokens):
            # Next token contains comma-separated tags to add
            tags_str = tokens[i + 1]
            add_tags = [tag.strip() for tag in tags_str.split(",") if tag.strip()]
            i += 2
        elif tokens[i].lower() == "removetags" and i + 1 < len(tokens):
            # Next token contains comma-separated tags to remove
            tags_str = tokens[i + 1]
            remove_tags = [tag.strip() for tag in tags_str.split(",") if tag.strip()]
            i += 2
        elif tokens[i].lower() == "due" and i + 1 < len(tokens):
            # Next token is the due date (YYYY-MM-DD or "none" to clear)
            due_date = tokens[i + 1]
            i += 2
        elif tokens[i].lower() == "recurrence" and i + 1 < len(tokens):
            # Next token is the recurrence pattern (daily/weekly/monthly/none)
            recurrence = tokens[i + 1]
            i += 2
        else:
            i += 1

    return (task_id, title, description, priority, add_tags, remove_tags, due_date, recurrence)


def get_help_text() -> str:
    """Get help text showing available commands.

    Returns:
        Multi-line help text string
    """
    return """Available commands:
  add <title> [description <desc>] [priority <high/medium/low>] [tags <tag1,tag2>]
                                  - Add a new task (priority defaults to medium)
  list                            - View all tasks
  update <id> [title <title>] [description <desc>] [priority <high/medium/low>]
              [addtags <tag1,tag2>] [removetags <tag1,tag2>]
                                  - Update task details and manage tags
  toggle <id>                     - Toggle task completion status
  complete <id>                   - Mark task as complete
  incomplete <id>                 - Mark task as incomplete
  delete <id>                     - Delete a task
  help                            - Show this help message
  quit                            - Exit the application

Examples:
  add Buy_groceries description Milk,eggs priority high tags shopping,urgent
  update 1 priority low addtags home
  update 1 removetags urgent addtags completed
  add Meeting tags work,important"""
