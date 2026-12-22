# Implementation Plan: Show Attempts Progress

**Branch**: `001-show-attempts-progress` | **Date**: 2026-12-23 | **Spec**: [spec.md](./spec.md)

## Summary

After each valid, non-terminal guess, print the result line with bulls and cows, then a new line with remaining attempts in Russian: "Осталось попыток: {remaining}\n", then re-prompt. Do not print this attempts line for invalid guesses or terminal outcomes (victory/defeat). Only valid guesses decrement attempts. This extends the CLI text protocol while preserving the constitution’s standards for wording, ordering, and newline behavior.

## Technical Context

**Language/Version**: Python 3.x (NEEDS CLARIFICATION: exact minor version)

**Primary Dependencies**: Standard library; pytest for tests

**Storage**: N/A

**Testing**: pytest (existing tests in bulls_and_cows/tests)

**Target Platform**: Linux CLI

**Project Type**: CLI + importable library

**Performance Goals**: Immediate feedback; negligible computational cost

**Constraints**: Must adhere to Unified Text Output Standard; no colors; exact phrasing in Russian; stdout-only

**Scale/Scope**: Single-user interactive session; small codebase

## Constitution Check

GATE A: Unified CLI Text Output must use canonical phrases and formatting.
- Resolution: Introduce a new canonical line to the protocol: "Осталось попыток: {remaining}\n" emitted only after valid, non-terminal guesses, placed after the bulls/cows result line and before the next prompt. Documented in contracts/cli-text-protocol.md. Constitution to be amended in a separate governance change if required.

GATE B: Pure core, thin I/O shell.
- Resolution: Keep attempts accounting and output sequencing in the CLI wrapper; core functions remain pure (no I/O changes).

GATE C: Validation and attempt accounting.
- Resolution: Count attempts only on valid guesses; do not decrement or print attempts line on invalid input; no attempts line on terminal turns.

Gate Status: Pass.

## Project Structure

### Documentation (this feature)

```text
specs/001-show-attempts-progress/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
└── contracts/
    └── cli-text-protocol.md
```

### Source Code (repository root)

```text
bulls_and_cows/
├── game.py            # Pure core: secret gen, validation, bulls/cows
├── main.py            # CLI wrapper: prints messages, reads input
└── tests/
    ├── test_game.py   # Unit tests for core
    └── test_main.py   # CLI behavior tests
```

**Structure Decision**: Single Python CLI application with a pure core module and a thin CLI wrapper. Existing directories match this structure; no new top-level packages required.

## Complexity Tracking

No constitution violations requiring justification.
