from __future__ import annotations
from typing import Dict, List, Optional
from src.domain.repositories.migration_task_repository import MigrationTaskRepository
from src.domain.entities.migration_task import MigrationTask
from src.domain.value_objects.task_id import TaskID


class InfraInMemoryMigrationTaskRepository(MigrationTaskRepository):
    """Infrastructure-level in-memory repository. Example of an infrastructure adapter that implements
    the domain repository interface. This mirrors the application-level in-memory adapter but lives
    in the infrastructure layer as required by the scaffold instructions.
    """

    def __init__(self):
        self._store: Dict[str, MigrationTask] = {}

    def add(self, task: MigrationTask) -> None:
        # In a real infra adapter you'd translate to DB rows here
        self._store[str(task.id)] = task

    def get_by_id(self, task_id: TaskID) -> Optional[MigrationTask]:
        return self._store.get(str(task_id))

    def list(self) -> List[MigrationTask]:
        return list(self._store.values())
