from __future__ import annotations
from typing import Optional
from src.domain.value_objects.task_id import TaskID


class MigrationTask:
    """Domain entity representing a migration task.

    Responsibilities:
    - Protect invariants in the constructor
    - Expose behavior related to the entity
    """

    def __init__(self, task_id: TaskID, name: str, description: Optional[str] = None):
        if not name or not name.strip():
            raise ValueError("MigrationTask name must be a non-empty string")
        self._id = task_id
        self._name = name.strip()
        self._description = description or ""
        self._status = "pending"

    @property
    def id(self) -> TaskID:
        return self._id

    @property
    def name(self) -> str:
        return self._name

    @property
    def description(self) -> str:
        return self._description

    @property
    def status(self) -> str:
        return self._status

    def start(self):
        self._status = "running"

    def complete(self):
        self._status = "completed"

    def to_dict(self) -> dict:
        return {
            "id": str(self._id),
            "name": self._name,
            "description": self._description,
            "status": self._status,
        }
