Application layer: contains use cases and DTOs. Use cases expose a single execute(dto) method and accept repository/service ports via constructor for dependency injection.

For the purposes of this scaffold a small in-memory adapter is provided under application/adapters for local wiring by interfaces during development.
