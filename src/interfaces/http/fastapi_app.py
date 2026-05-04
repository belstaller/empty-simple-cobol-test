from __future__ import annotations
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from src.application.dtos.create_migration_task_dto import CreateMigrationTaskDTO
from src.application.use_cases.create_migration_task import CreateMigrationTaskUseCase
from src.application.adapters.in_memory_migration_task_repo import InMemoryMigrationTaskRepository
from src.domain.value_objects.task_id import TaskID

app = FastAPI(title="Migration Task Generation Test")

# Pydantic schemas for HTTP layer (interfaces layer)
class CreateTaskRequest(BaseModel):
    name: str
    description: str | None = None

class TaskResponse(BaseModel):
    id: str
    name: str
    description: str | None
    status: str

# Wiring: for demo purposes we use the simple application adapter (in-memory) so interfaces layer
# does not import infrastructure (architecture rule). For production, a composition root should
# live outside the domain and application layers to wire infra implementations.
_repository = InMemoryMigrationTaskRepository()
_use_case = CreateMigrationTaskUseCase(_repository)


@app.post("/api/tasks", response_model=TaskResponse)
def create_task(payload: CreateTaskRequest):
    dto = CreateMigrationTaskDTO(payload.name, payload.description)
    result = _use_case.execute(dto)
    return TaskResponse(**result.to_dict())


@app.get("/api/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: str):
    try:
        tid = TaskID(task_id)
    except Exception:
        raise HTTPException(status_code=400, detail="invalid task id")
    task = _repository.get_by_id(tid)
    if not task:
        raise HTTPException(status_code=404, detail="not found")
    return TaskResponse(**task.to_dict())
