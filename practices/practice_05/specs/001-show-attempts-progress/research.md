# Research: Show Attempts Progress

## Decisions

1. Attempts Line Wording
   - Decision: Use exact Russian phrase "Осталось попыток: {remaining}\n".
   - Rationale: Matches spec and remains consistent with constitution’s language, punctuation, and newline rules.
   - Alternatives considered: "Попыток осталось: {remaining}" (rejected to avoid introducing alternate phrasing), adding leading spaces (rejected; attempts line is its own status line without indent).

2. When To Print Attempts
   - Decision: Only after valid, non-terminal guesses; not after invalid input; not on winning or losing turns.
   - Rationale: Follows Validation And Attempt Accounting principle and avoids redundant messages at terminal states.
   - Alternatives considered: Always print after any input (rejected—would display stale or misleading counts after invalid input and clutter terminal messages).

3. Output Ordering
   - Decision: For valid, non-terminal turns: result line → attempts line → prompt.
   - Rationale: Keeps immediate feedback on correctness first, then context on remaining chances, then prompt.
   - Alternatives considered: attempts line before result (rejected, degrades readability of per-turn feedback hierarchy).

4. Attempt Counter Semantics
   - Decision: Decrement only after a valid guess has been accepted and evaluated; remaining = max_attempts - attempts_used.
   - Rationale: Aligns with existing behavior and constitution.
   - Alternatives considered: Pre-decrement on input (rejected due to invalid input policy).

## Open Questions

- Python minor version: Marked as NEEDS CLARIFICATION in plan; non-blocking for design.
