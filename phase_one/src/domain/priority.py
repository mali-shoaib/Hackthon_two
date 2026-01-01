"""Priority enum - Domain model for task priority levels."""

from enum import Enum


class Priority(Enum):
    """Task priority levels for urgency classification.

    Attributes:
        HIGH: Urgent, time-sensitive tasks requiring immediate attention
        MEDIUM: Standard priority tasks (default for new tasks)
        LOW: Non-urgent tasks that can be deferred
    """
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


# Priority ordering for sorting (highest to lowest urgency)
PRIORITY_ORDER = {
    Priority.HIGH: 3,
    Priority.MEDIUM: 2,
    Priority.LOW: 1
}
