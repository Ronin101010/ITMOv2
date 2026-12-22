# Implementation Plan: Bulls and Cows Progress Scoring

**Branch**: `001-bulls-cows-progress` | **Date**: 2026-12-23 | **Spec**: [spec.md](./spec.md)

**Note**: This template is filled in by the `/speckit.plan` command; its definition describes the execution workflow.

## Summary

Provide a pure scoring function that returns an integer percentage (0–100) representing progress toward the secret number based solely on (bulls, cows, N). No I/O or UI; the main/UI team consumes the function to show feedback.

## Technical Context

<!--
  ACTION REQUIRED: Replace the content in this section with the technical details
  for the project. The structure here is presented in advisory capacity to guide
  the iteration process.
-->

**Language/Version**: NEEDS CLARIFICATION

**Primary Dependencies**: None (pure function)

**Storage**: N/A

**Testing**: NEEDS CLARIFICATION

**Target Platform**: NEEDS CLARIFICATION

**Project Type**: CLI game with pure core function

**Performance Goals**: Trivial CPU use; score calculation < 1 ms

**Constraints**: Pure, deterministic, no I/O or globals

**Scale/Scope**: Local CLI game; negligible scale concerns

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Gates:
- Unified CLI Text Output: Not applicable to core function (no I/O). UI layer remains responsible.
- Pure Core, Thin I/O Shell: PASS (pure function requirement FR-010).
- Validation And Attempt Accounting: PASS (function validates inputs; does not alter attempts).
- Minimal Tests For Core Rules: Will add unit tests covering key points and monotonicity.
- Simplicity And Consistency: PASS (single pure function, simple signature).

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (/speckit.plan command)
├── data-model.md        # Phase 1 output (/speckit.plan command)
├── quickstart.md        # Phase 1 output (/speckit.plan command)
├── contracts/           # Phase 1 output (/speckit.plan command)
└── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
```

### Source Code (repository root)
<!--
  ACTION REQUIRED: Replace the placeholder tree below with the concrete layout
  for this feature. Delete unused options and expand the chosen structure with
  real paths (e.g., apps/admin, packages/something). The delivered plan must
  not include Option labels.
-->

```text
src/
└── core/
    └── progress/           # scoring function implementation (pure)

tests/
└── unit/
    └── progress/           # unit tests for scoring function
```

**Structure Decision**: Single-project CLI with core logic separated under `src/core/` and tests under `tests/unit/`.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |
