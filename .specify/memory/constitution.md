<!--
Sync Impact Report:
- Version change: null → 1.0.0 (initial ratification)
- Modified principles: None (initial)
- Added sections: Core Principles (5), Technology Constraints, Development Workflow, Governance
- Removed sections: None
- Templates requiring updates:
  - ✅ plan-template.md - Constitution Check section already supports dynamic content
  - ✅ spec-template.md - Already aligned with spec-driven development
  - ✅ tasks-template.md - Already supports OOP-based design patterns
  - ✅ No command files found requiring updates
- Follow-up TODOs: None
-->

# In-Memory Python Console Todo App Constitution

## Core Principles

### I. Spec-Driven Development

All development MUST be driven by feature specifications and implementation plans. The
specification is the authoritative source of requirements and MUST be created before
any code is written. Specifications MUST include prioritized user stories (P1, P2, P3),
independent test criteria, and measurable success outcomes.

**Rationale**: Spec-driven development ensures alignment between requirements and implementation,
enables independent testing of user stories, and supports incremental delivery of value.

### II. Code Quality Standards

All Python code MUST be clean, readable, and follow Python best practices. Code MUST be
implemented via Claude Code with minimal human intervention. All code MUST use modular,
object-oriented design with clear class boundaries, single-responsibility methods, and
explicit type hints where applicable.

**Rationale**: Clean code ensures maintainability, readability, and extensibility. OOP design
enables clear separation of concerns and makes the codebase easier to understand and modify.

### III. Separation of Concerns

Each component MUST have a single, well-defined responsibility. Models, services, and CLI
interfaces MUST be separated into distinct modules. Logic MUST NOT be mixed with presentation.
Error handling MUST be explicit and centralized where appropriate.

**Rationale**: Clear separation of concerns makes the codebase more maintainable, testable,
and easier to reason about. It also enables independent evolution of different system layers.

### IV. In-Memory Determinism

All storage and state MUST be in-memory only. No files, databases, or persistent storage
mechanisms are permitted. All operations MUST be deterministic and reproducible. State
MUST be encapsulated and managed through well-defined interfaces.

**Rationale**: In-memory storage ensures simplicity, eliminates persistence-related complexity,
and guarantees deterministic, reproducible behavior for testing and demonstration purposes.

### V. Reproducible Execution

The application MUST provide a CLI interface with deterministic behavior. All user inputs
MUST be validated explicitly. Errors MUST be handled gracefully with clear, actionable
messages. The CLI MUST provide consistent output formats for scripting and automation.

**Rationale**: Reproducible CLI execution ensures reliable testing, enables automation, and
provides clear user feedback for debugging and validation.

## Technology Constraints

### Language and Platform
- Language: Python 3.x (version specified in plan.md)
- Platform: Console/CLI only
- No GUI components or web frameworks permitted
- No persistent storage mechanisms (files, databases, caches)

### Dependencies
- Dependencies MUST be explicitly justified in the implementation plan
- Use standard library wherever possible
- External dependencies MUST be minimal and well-documented
- No manual coding by the user - all implementation via Claude Code

### Execution Environment
- Application runs as a standalone CLI program
- No server or daemon mode required
- Single-process execution model
- No external service dependencies

## Development Workflow

### Specification First
Every feature MUST start with a specification created via `/sp.spec`. Specifications MUST
include user stories, acceptance criteria, and measurable success outcomes.

### Planning Before Implementation
After specification, a plan MUST be created via `/sp.plan` that addresses architectural
decisions, interfaces, and non-functional requirements. The plan MUST pass constitution
checks before proceeding.

### Task Generation and Execution
Tasks MUST be generated from the plan via `/sp.tasks` and organized by user story priority.
Tasks MUST be executable via `/sp.implement` with clear acceptance criteria.

### Code Quality Gates
- All code MUST follow the separation of concerns principle
- All user inputs MUST be validated explicitly
- All errors MUST be handled with clear messages
- All code MUST be tested against acceptance scenarios

### Incremental Delivery
User stories MUST be independently testable and deliverable. Priority order (P1 → P2 → P3)
MUST be respected. Each story MUST be validated before proceeding to the next.

## Governance

### Constitution Authority
This constitution supersedes all other development practices. All implementation plans,
tasks, and code changes MUST comply with these principles. Violations MUST be justified
in the plan.md complexity tracking section and approved before implementation.

### Amendment Process
1. Proposed amendments MUST be documented with rationale
2. Amendments affecting core principles require version MAJOR increment
3. Amendments adding guidance require version MINOR increment
4. Clarifications and wording changes require version PATCH increment
5. All amendments MUST propagate to dependent templates (plan-template.md, spec-template.md,
   tasks-template.md)

### Versioning
Constitution follows semantic versioning (MAJOR.MINOR.PATCH):
- MAJOR: Backward-incompatible principle removals or redefinitions
- MINOR: New principles or materially expanded guidance
- PATCH: Clarifications, wording fixes, non-semantic refinements

### Compliance Review
All PRs and implementation work MUST verify compliance with the constitution. The plan
template includes a Constitution Check section that MUST be completed before Phase 0 research.
Non-compliant changes MUST NOT proceed without explicit justification and approval.

**Version**: 1.0.0 | **Ratified**: 2026-01-02 | **Last Amended**: 2026-01-02
