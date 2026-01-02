from dataclasses import dataclass, field
from typing import ClassVar

@dataclass
class Todo:
    id: int
    description: str
    completed: bool = False
    _next_id: ClassVar[int] = 1 # Class variable to manage auto-incrementing IDs

    def __post_init__(self):
        if self.id is None:
            self.id = Todo._next_id
            Todo._next_id += 1
