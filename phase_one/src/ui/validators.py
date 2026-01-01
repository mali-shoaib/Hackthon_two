"""Input validation utilities for UI layer."""

import re
from datetime import date
from typing import Optional

from ..domain.priority import Priority
from ..domain.recurrence import Recurrence


def is_valid_tag(tag: str) -> bool:
    """Validate tag format.

    Args:
        tag: Tag string to validate

    Returns:
        True if valid, False otherwise

    Valid tags:
        - 1-50 characters long
        - Contain only lowercase letters, numbers, and hyphens
        - Not empty after stripping whitespace
    """
    if not tag:
        return False

    normalized = tag.lower().strip()

    if not normalized or len(normalized) > 50:
        return False

    # Check format: alphanumeric and hyphens only
    return bool(re.match(r'^[a-z0-9-]+$', normalized))


def parse_priority(input_str: str) -> Optional[Priority]:
    """Parse priority string to Priority enum (case-insensitive).

    Args:
        input_str: Priority string from user input

    Returns:
        Priority enum value if valid, None if invalid

    Accepts:
        - "high", "HIGH", "High" → Priority.HIGH
        - "medium", "MEDIUM", "Medium", "med" → Priority.MEDIUM
        - "low", "LOW", "Low" → Priority.LOW
    """
    if not input_str:
        return None

    normalized = input_str.strip().upper()

    # Map user input to Priority enum
    priority_map = {
        "HIGH": Priority.HIGH,
        "H": Priority.HIGH,
        "MEDIUM": Priority.MEDIUM,
        "MED": Priority.MEDIUM,
        "M": Priority.MEDIUM,
        "LOW": Priority.LOW,
        "L": Priority.LOW,
    }

    return priority_map.get(normalized)


def validate_tag_format(tag: str) -> str:
    """Validate and normalize a tag, raising error if invalid.

    Args:
        tag: Tag to validate

    Returns:
        Normalized tag (lowercase, stripped)

    Raises:
        ValueError: If tag format is invalid
    """
    if not tag or not tag.strip():
        raise ValueError("Tag cannot be empty")

    normalized = tag.lower().strip()

    if len(normalized) > 50:
        raise ValueError(f"Tag too long: '{tag}' (max 50 characters)")

    if not re.match(r'^[a-z0-9-]+$', normalized):
        raise ValueError(
            f"Invalid tag format: '{tag}'. "
            "Tags must contain only letters, numbers, and hyphens (e.g., work, team-meeting)"
        )

    return normalized


def validate_due_date(date_str: str) -> date:
    """Validate and parse due date in YYYY-MM-DD format.

    Args:
        date_str: Date string to validate

    Returns:
        Parsed date object

    Raises:
        ValueError: If format invalid or date doesn't exist
        Error message: "Invalid date format. Use YYYY-MM-DD"

    Examples:
        validate_due_date("2025-12-31")  # date(2025, 12, 31)
        validate_due_date("2025-02-30")  # ValueError (invalid date)
        validate_due_date("31-12-2025")  # ValueError (wrong format)
    """
    try:
        return date.fromisoformat(date_str)
    except ValueError:
        raise ValueError("Invalid date format. Use YYYY-MM-DD")


def parse_recurrence(input_str: str) -> Optional[Recurrence]:
    """Parse recurrence string to Recurrence enum (case-insensitive).

    Args:
        input_str: Recurrence string from user input

    Returns:
        Recurrence enum value if valid, None if "none" or empty

    Accepts:
        - "daily", "DAILY", "Daily" → Recurrence.DAILY
        - "weekly", "WEEKLY", "Weekly" → Recurrence.WEEKLY
        - "monthly", "MONTHLY", "Monthly" → Recurrence.MONTHLY
        - "none", "NONE", "", None → None

    Returns None for invalid input (caller decides error handling)

    Example:
        parse_recurrence("daily")    # Recurrence.DAILY
        parse_recurrence("WEEKLY")   # Recurrence.WEEKLY
        parse_recurrence("none")     # None
        parse_recurrence("yearly")   # None (invalid)
    """
    if not input_str or input_str.strip().upper() == "NONE":
        return None

    normalized = input_str.strip().upper()

    # Map user input to Recurrence enum
    recurrence_map = {
        "DAILY": Recurrence.DAILY,
        "WEEKLY": Recurrence.WEEKLY,
        "MONTHLY": Recurrence.MONTHLY,
    }

    return recurrence_map.get(normalized)


def validate_recurrence(input_str: str) -> Optional[Recurrence]:
    """Validate and parse recurrence, raising error if invalid.

    Args:
        input_str: Recurrence string to validate

    Returns:
        Recurrence enum value or None if "none"

    Raises:
        ValueError: If recurrence invalid
        Error message: "Invalid recurrence. Choose: daily, weekly, monthly, none"

    Example:
        validate_recurrence("daily")   # Recurrence.DAILY
        validate_recurrence("yearly")  # ValueError
    """
    result = parse_recurrence(input_str)

    # If input was provided but parsing returned None (invalid value, not "none")
    if input_str and input_str.strip().upper() != "NONE" and result is None:
        raise ValueError("Invalid recurrence. Choose: daily, weekly, monthly, none")

    return result
