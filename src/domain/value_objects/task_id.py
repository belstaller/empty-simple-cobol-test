from __future__ import annotations
import uuid


class TaskID:
    """Value Object representing a Task ID (UUID).

    Immutable and equality-by-value.
    """

    def __init__(self, value: str | uuid.UUID | None = None):
        if value is None:
            self._value = uuid.uuid4()
        elif isinstance(value, uuid.UUID):
            self._value = value
        else:
            # expect string
            self._value = uuid.UUID(value)

    def __str__(self) -> str:
        return str(self._value)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, TaskID):
            return False
        return self._value == other._value

    def __hash__(self) -> int:
        return hash(self._value)
