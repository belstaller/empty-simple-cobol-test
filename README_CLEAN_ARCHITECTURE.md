Clean Architecture notes for this scaffold:

- domain: pure business rules. No external dependencies allowed.
- application: orchestrates domain objects and exposes use cases. Imports domain only.
- infrastructure: implements adapters for I/O (DB, HTTP clients, etc.). Can import domain and application.
- interfaces: controllers and entry points. Should import application only and must not import infrastructure.

Wiring note: To avoid violating the rule that interfaces must not import infrastructure, this scaffold includes a lightweight in-memory adapter in application/adapters for local development and demo purposes. Replace the local wiring with a proper composition root when integrating real infrastructure.
