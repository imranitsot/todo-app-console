"""Todo domain model"""
from dataclasses import dataclass


@dataclass
class Todo:
    """
    Represents a todo item.

    Attributes:
        id: Unique sequential integer identifier (≥ 1)
        title: Non-empty task name
        description: Optional task details (default: empty string)
        completed: Completion status (default: False)
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False

    def __post_init__(self):
        """Validate todo data after initialization."""
        if self.id < 1:
            raise ValueError("Todo ID must be positive integer ≥ 1")
        if not self.title or not self.title.strip():
            raise ValueError("Todo title cannot be empty")
        # Strip whitespace from title
        self.title = self.title.strip()
