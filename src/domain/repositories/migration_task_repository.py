from __future__ import annotations
from abc import ABC, abstractmethod
from typing import Optional, List
from src.domain.entities.migration_task import MigrationTask
from src.domain.value_objects.task_id import TaskID


class MigrationTaskRepository(ABC):
    """Repository interface for MigrationTask. Domain layer only defines WHAT operations are available."""

    @abstractmethod
    def add(self, task: MigrationTask) -> None:
        raise NotImplementedError

    @abstractmethod
    def get_by_id(self, task_id: TaskID) -> Optional[MigrationTask]:
        raise NotImplementedError

    @abstractmethod
    def list(self) -> List[MigrationTask]:
        raise NotImplementedError
