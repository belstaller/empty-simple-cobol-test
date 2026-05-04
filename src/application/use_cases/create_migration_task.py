from __future__ import annotations
from src.application.dtos.create_migration_task_dto import CreateMigrationTaskDTO
from src.application.dtos.migration_task_result_dto import MigrationTaskResultDTO
from src.domain.value_objects.task_id import TaskID
from src.domain.entities.migration_task import MigrationTask
from typing import Protocol


class MigrationTaskRepositoryPort(Protocol):
    """Port defining repository operations needed by the use case.

    This is a protocol used by the use case so the actual implementation can be provided
    by an adapter (application adapter for local wiring, or infrastructure implementation).
    """

    def add(self, task: MigrationTask) -> None:  # pragma: no cover - interface
        ...

    def get_by_id(self, task_id: TaskID) -> MigrationTask | None:  # pragma: no cover - interface
        ...


class CreateMigrationTaskUseCase:
    """A single-use case class with execute(dto) method."""

    def __init__(self, repository: MigrationTaskRepositoryPort):
        self._repository = repository

    def execute(self, dto: CreateMigrationTaskDTO) -> MigrationTaskResultDTO:
        # Business logic lives in domain; here we orchestrate creation
        task_id = TaskID()
        task = MigrationTask(task_id, dto.name, dto.description)
        self._repository.add(task)
        return MigrationTaskResultDTO(str(task_id), task.name, task.description, task.status)
