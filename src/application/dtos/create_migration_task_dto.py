from __future__ import annotations
from typing import Optional


class CreateMigrationTaskDTO:
    def __init__(self, name: str, description: Optional[str] = None):
        self.name = name
        self.description = description
