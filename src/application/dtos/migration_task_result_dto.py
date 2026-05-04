from __future__ import annotations
from typing import Optional


class MigrationTaskResultDTO:
    def __init__(self, id: str, name: str, description: Optional[str], status: str):
        self.id = id
        self.name = name
        self.description = description
        self.status = status

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "status": self.status,
        }
