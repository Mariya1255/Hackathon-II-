# ADR-002: Technology Stack & Storage Approach

> **Scope**: Document decision clusters, not individual technology choices. Group related decisions that work together (e.g., "Frontend Stack" not separate ADRs for framework, styling, deployment).

- **Status:** Accepted
- **Date:** 2026-01-02
- **Feature:** 001-console-todo-app
- **Context:** Building a Phase I todo application for demonstrating spec-driven agentic development. Constraints require in-memory storage only, no persistence, no external dependencies, and Python 3.13+ as the language. Constitution requires in-memory determinism and minimal dependencies.

<!-- Significance checklist (ALL must be true to justify this ADR)
     1) Impact: Long-term consequence for architecture/platform/security?
     2) Alternatives: Multiple viable options considered with tradeoffs?
     3) Scope: Cross-cutting concern (not an isolated detail)?
     If any are false, prefer capturing as a PHR note instead of an ADR. -->

## Decision

**Integrated Technology Stack:**
- **Language**: Python 3.13+
- **Dependencies**: Standard library only (no external packages)
- **Storage**: Dict-based in-memory collection with auto-incrementing integer keys
- **CLI Framework**: Python cmd.Cmd class for interactive menu-driven interface

**Storage Architecture:**
```python
{
    1: Task(id=1, description="...", completed=False),
    2: Task(id=2, description="...", completed=True),
    # auto-incrementing sequential IDs
}
```

**Performance Characteristics:**
- Add/Update/Delete/Complete: O(1) - dictionary operations
- List All: O(n) - linear iteration (acceptable for 100+ tasks)
- All operations: <1 second requirement (validated at ~0.001-0.1ms)

**Key Design Decisions:**
- No persistence (constitution-mandated)
- Task IDs are sequential starting from 1 (user-friendly)
- Deleted IDs are not reused (simplifies implementation)
- All state encapsulated in TaskStore class

<!-- For technology stacks, list all components:
     - Framework: Next.js 14 (App Router)
     - Styling: Tailwind CSS v3
     - Deployment: Vercel
     - State Management: React Context (start simple)
-->

## Consequences

### Positive

- **Zero Dependencies**: Standard library only ensures no version conflicts, easy installation
- **High Performance**: O(1) operations meet all performance requirements (<1 second)
- **Simplicity**: No package management, no build steps, no dependency resolution
- **Determinism**: In-memory storage ensures reproducible behavior (Constitution IV compliance)
- **Portability**: Runs anywhere with Python 3.13+ (Windows, Linux, macOS)
- **Fast Startup**: No dependency loading, application ready in <2 seconds
- **Clear Abstraction**: Dict-based storage provides natural task identification
- **Agentic Demo**: Simple stack demonstrates spec-driven workflow without complexity

### Negative

- **No Persistence**: All data lost on application exit (by design)
- **Single Session**: Cannot support long-term task management across sessions
- **Limited Scalability**: In-memory only, no support for 1000+ tasks efficiently
- **No Search/Filter**: Dict lookup only supports ID-based access (no text search)
- **Feature Limitations**: Cannot add priority, due dates, or advanced features without redesign
- **No Multi-User**: In-memory state cannot be shared across users or instances
- **Testing Constraints**: Integration testing requires more setup (no database rollback)

## Alternatives Considered

**Alternative A: File-Based Storage (JSON/CSV)**
- Persist tasks to local files between sessions
- Why Rejected: Violates constitution "in-memory only" constraint, adds I/O complexity
- Tradeoff: Provides persistence but violates Phase I scope, introduces file system dependencies

**Alternative B: SQLite Database**
- Use sqlite3 standard library module for structured storage
- Why Rejected: Over-engineering for Phase I, violates "in-memory only", adds SQL complexity
- Tradeoff: Better query capabilities but violates Phase I constraints and simplicity goal

**Alternative C: External Dependencies (Click, Typer, Rich)**
- Use modern CLI libraries for better UX
- Why Rejected: Constitution Principle II requires minimal dependencies, standard library sufficient
- Tradeoff: Better UX but violates minimal dependency principle, adds complexity

**Alternative D: List-Based Storage with Indexes**
- Store tasks in list, use integer indexes for identification
- Why Rejected: Index shifting on delete confuses users, requires renumbering
- Tradeoff: Simpler structure but poor user experience (task IDs change)

**Alternative E: UUID-Based Task Identification**
- Use UUIDs instead of sequential integers for task IDs
- Why Rejected: UUIDs are hard to type and remember, sequential IDs more user-friendly
- Tradeoff: Better for distributed systems but unnecessary for single-user CLI

**Selected Stack (Python 3.13+ + Standard Library + Dict Storage):**
- Fully satisfies all constitution constraints (in-memory, minimal dependencies)
- Meets all performance requirements (operations <1 second, 100+ tasks)
- Provides user-friendly task identification (sequential IDs)
- Zero dependency overhead for clean agentic demonstration
- Natural abstraction point for future persistence (Phase II+)

## References

- Feature Spec: [spec.md](../specs/001-console-todo-app/spec.md)
- Implementation Plan: [plan.md](../specs/001-console-todo-app/plan.md)
- Research Findings: [research.md](../specs/001-console-todo-app/research.md)
- Data Model Design: [data-model.md](../specs/001-console-todo-app/data-model.md)
- Related ADRs: ADR-001 (Four-Layer Architecture Pattern)
- Constitution: [.specify/memory/constitution.md](../.specify/memory/constitution.md) (Principle IV: In-Memory Determinism, Principle II: Code Quality Standards)
