# Migration task generation test

A minimal production-ready boilerplate demonstrating Clean Architecture with a Python FastAPI backend and a Next.js frontend.

This repository is scaffolded to follow the provided Clean Architecture rules. All backend source code lives under src/ and is organized into the four layers:

- src/domain/         → Entities, Value Objects, Domain Services, Repository Interfaces
- src/application/    → Use Cases, DTOs, Application Services, and a small in-memory adapter used for local wiring
- src/infrastructure/ → External adapters and repository implementations (example in-memory implementation)
- src/interfaces/     → FastAPI controllers and HTTP entrypoints

Important: Several CLAUDE.md files and architecture.json already exist and must not be modified. This scaffold respects those files and follows the dependency rules:

interfaces → application → domain
infrastructure → application → domain

Quickstart (development)

1. Backend (FastAPI)

- Create a virtual environment and activate it

  python -m venv .venv
  source .venv/bin/activate  # macOS / Linux
  .venv\Scripts\activate     # Windows

- Install dependencies (do not run during scaffold creation)

  pip install -r requirements.txt

- Run the FastAPI app

  uvicorn src.interfaces.http.fastapi_app:app --reload --host 127.0.0.1 --port 8000

- API endpoints
  - POST /api/tasks  — create a migration task (JSON)
  - GET  /api/tasks/{task_id} — get created task

2. Frontend (Next.js)

- Move to the web/ directory

  cd web
  npm install
  npm run dev

- Open http://localhost:3000

Project layout (backend)

src/
├── domain/
│   ├── entities/
│   ├── value_objects/
│   └── repositories/
├── application/
│   ├── dtos/
│   ├── use_cases/
│   └── adapters/  (small in-memory adapter for local dev wiring)
├── infrastructure/
│   └── repositories/ (example infra implementation)
└── interfaces/
    └── http/ (FastAPI entrypoint)

Why this layout?

- Domain contains pure business rules and no external dependencies.
- Application orchestrates domain objects and exposes use cases with an execute(dto) API.
- Infrastructure implements repository adapters, DB clients, or other I/O.
- Interfaces translate external requests into use case calls (FastAPI controllers, CLI, etc.).

Notes

- Do not commit secrets or install dependencies as part of this scaffold step.
- This scaffold includes examples only; replace adapters with production-grade implementations as needed.

