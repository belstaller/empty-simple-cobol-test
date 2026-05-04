from __future__ import annotations
from typing import Dict, List, Optional
from src.domain.repositories.migration_task_repository import MigrationTaskRepository
from src.domain.entities.migration_task import MigrationTask
from src.domain.value_objects.task_id import TaskID


class InMemoryMigrationTaskRepository(MigrationTaskRepository):
    """A simple in-memory implementation used for quick wiring in development and tests.

    Note: For production use, implement a repository under src/infrastructure/ that talks to a DB.
    """

    def __init__(self):
        self._store: Dict[str, MigrationTask] = {}

    def add(self, task: MigrationTask) -> None:
        self._store[str(task.id)] = task

    def get_by_id(self, task_id: TaskID) -> Optional[MigrationTask]:
        return self._store.get(str(task_id))

    def list(self) -> List[MigrationTask]:
        return list(self._store.values())
