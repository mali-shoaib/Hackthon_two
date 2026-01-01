"""Recurrence patterns for task automation.

This module defines the recurrence patterns available for automated task rescheduling.
"""

from enum import Enum


class Recurrence(Enum):
    """Task recurrence patterns for automated rescheduling.

    Attributes:
        DAILY: Task repeats every day (next occurrence = current date + 1 day)
        WEEKLY: Task repeats every 7 days (next occurrence = current date + 7 days)
        MONTHLY: Task repeats on the same day each month (with month-end clamping)

    Note:
        NONE (no recurrence) is represented by None rather than an enum value.
        This matches the pattern used for optional attributes in the Task model.
    """

    DAILY = "Daily"
    WEEKLY = "Weekly"
    MONTHLY = "Monthly"
