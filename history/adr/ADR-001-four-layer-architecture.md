# ADR-001: Four-Layer Architecture Pattern

> **Scope**: Document decision clusters, not individual technology choices. Group related decisions that work together (e.g., "Frontend Stack" not separate ADRs for framework, styling, deployment).

- **Status:** Accepted
- **Date:** 2026-01-02
- **Feature:** 001-console-todo-app
- **Context:** Building a simple CLI todo application that requires spec-driven development with clean separation of concerns. Constitution requires modular, object-oriented design with clear class boundaries and separation of logic from presentation.

<!-- Significance checklist (ALL must be true to justify this ADR)
     1) Impact: Long-term consequence for architecture/platform/security?
     2) Alternatives: Multiple viable options considered with tradeoffs?
     3) Scope: Cross-cutting concern (not an isolated detail)?
     If any are false, prefer capturing as a PHR note instead of an ADR. -->

## Decision

Four-layer separation pattern for command-line application:
- **CLI Layer**: Input parsing, command handling, output formatting (src/cli/)
- **Service Layer**: Business logic, validation rules, error handling (src/services/)
- **Domain Layer**: Core entities with encapsulated state (src/models/)
- **Storage Layer**: In-memory data management and lifecycle (src/storage/)

**Architecture Flow:**
User Input → CLI Layer → Service Layer → Storage Layer → Domain Objects → Response → CLI Output

**Layer Responsibilities:**
- CLI: Parses commands, validates input format, displays formatted results
- Service: Enforces business rules, validates business constraints, coordinates operations
- Domain: Encapsulates entity behavior, maintains invariants
- Storage: Manages task lifecycle, provides CRUD operations

<!-- For technology stacks, list all components:
     - Framework: Next.js 14 (App Router)
     - Styling: Tailwind CSS v3
     - Deployment: Vercel
     - State Management: React Context (start simple)
-->

## Consequences

### Positive

- **Clear Separation**: Each layer has single responsibility, making code easier to understand and maintain
- **Testability**: Layers can be tested independently (unit tests per layer, integration tests for flow)
- **Scalability**: Architecture supports adding features (e.g., search, filtering) without restructuring
- **Extensibility**: Storage layer abstraction allows future migration to persistence without affecting upper layers
- **Compliance**: Fully satisfies Constitution Principle III (Separation of Concerns)
- **Developer Experience**: Clear structure helps new developers understand codebase quickly

### Negative

- **Over-Engineering**: Four layers may be excessive for a simple CLI application
- **Boilerplate**: Requires more files and indirection than monolithic approach
- **Learning Curve**: New developers must understand layered pattern
- **Complexity**: Debugging requires tracing across multiple layers
- **Dependency Management**: Changes may require modifications across multiple layers

## Alternatives Considered

**Alternative A: Monolithic Script**
- Single Python file containing all logic mixed with presentation
- Why Rejected: Violates separation of concerns, difficult to test and maintain
- Tradeoff: Simpler structure but unmaintainable as features grow

**Alternative B: Two-Layer (UI + Business)**
- CLI handling + combined business/storage logic in single service layer
- Why Rejected: Storage abstraction lost, difficult to add persistence later
- Tradeoff: Less indirection but couples business logic to storage implementation

**Alternative C: MVC Pattern (Model-View-Controller)**
- Model (data), View (output), Controller (input/business logic)
- Why Rejected: MVC is optimized for GUI/web apps, not CLI applications
- Tradeoff: Well-known pattern but less natural for command-line interfaces

**Selected Four-Layer Approach:**
- Best balance of structure and simplicity for CLI application
- Storage abstraction enables future extensibility (files, database)
- Clear boundaries support independent testing and team development
- Aligns with constitution principles for clean, modular code

## References

- Feature Spec: [spec.md](../specs/001-console-todo-app/spec.md)
- Implementation Plan: [plan.md](../specs/001-console-todo-app/plan.md)
- Data Model Design: [data-model.md](../specs/001-console-todo-app/data-model.md)
- Related ADRs: ADR-002 (Technology Stack & Storage Approach)
- Constitution: [.specify/memory/constitution.md](../.specify/memory/constitution.md) (Principle III: Separation of Concerns)
