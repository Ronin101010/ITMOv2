<!--
Sync Impact Report

Version change: none → 1.0.0
Modified principles: (initial adoption)
Added sections: Core Principles; Unified Text Output Standard; Development Workflow; Governance
Removed sections: none
Follow-up TODOs: none
-->

# Bulls and Cows Constitution

## Core Principles

### I. Unified CLI Text Output (NON-NEGOTIABLE)
All user-visible CLI messages MUST follow the canonical phrases and formatting defined in
“Unified Text Output Standard”. This standard fixes wording, spacing, punctuation, and where
values appear. Messages are emitted to stdout; interactive prompts use a trailing space. No
ANSI colors or emojis. Encoding is UTF-8.

Rationale: Stable, predictable strings make behavior consistent for users and tests.

### II. Pure Core, Thin I/O Shell
Game rules (secret generation, validation, bulls/cows counting) MUST be implemented in pure
functions with no I/O or global state. CLI interaction is limited to a thin wrapper.

Rationale: Purity simplifies testing and avoids tight coupling between logic and interface.

### III. Validation And Attempt Accounting
Only valid guesses count toward the attempt limit. A valid guess is exactly N unique digits,
all numeric, matching the configured length. Bulls/cows are computed for same-length inputs.

Rationale: This matches common expectations and prevents penalty for malformed input.

### IV. Minimal Tests For Core Rules
Core functions MUST have unit tests covering: secret generation constraints; guess validation;
bulls/cows tally including edge positions and repeated digits in input.

Rationale: Lightweight tests keep regressions low without overburdening a small project.

### V. Simplicity And Consistency
Prefer straightforward implementations and clear naming. Avoid premature abstractions.
Keep messages and behaviors consistent with the standard; avoid introducing alternate phrasings.

Rationale: Small projects benefit most from clarity and consistency over extensibility.

## Unified Text Output Standard

This section defines the exact CLI text protocol. Curly-braced tokens denote interpolated values.
All lines end with a single newline (\n). No trailing whitespace except where leading spaces are
explicitly defined.

- Greeting: "Я загадал {length} уникальных цифр. Первая — не 0.\n"
- Prompt (interactive): "Ваш вариант: " (note trailing space, newline provided by user input)
- Invalid guess: "Нужно {length} уникальных цифр.\n"
- Result line: "  Быки: {bulls}, Коровы: {cows}\n" (two leading spaces)
- Victory: "Победа! Попыток: {attempts}. Загадано: {secret}\n"
- Defeat: "Попытки закончились. Загаданное число: {secret}\n"

Additional constraints:
- Language: Russian. Encoding: UTF-8.
- Punctuation and capitalization MUST match exactly as shown (including the long dash “—”).
- No extra blank lines before/after messages.
- stdout is used for all messages; stderr is reserved for unexpected runtime failures only.

## Development Workflow

- Keep core logic in importable modules; keep CLI in the entry script.
- Tests run on core modules; they MUST not depend on stdin/stdout.
- Small PRs with focused changes. Ensure message text changes are reflected here first.
- Version bumps to this constitution follow Semantic Versioning as defined below.

## Governance

This constitution defines non-negotiable standards for this project’s behavior and workflow.
Amendments:
- Propose changes via PR updating this document.
- Explain the motivation and impact; update tests and code after merge as needed.
- Version this document using Semantic Versioning (CONSTITUTION_VERSION):
  - MAJOR: Remove or redefine a principle/standard incompatibly.
  - MINOR: Add or materially expand a principle/section.
  - PATCH: Clarify wording without changing intent.

Compliance:
- Reviewers verify new/changed messages conform to “Unified Text Output Standard”.
- CI or tests SHOULD assert canonical strings where applicable.

**Version**: 1.0.0 | **Ratified**: 2026-12-23 | **Last Amended**: 2026-12-23
