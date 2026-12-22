# Feature Specification: Show Attempts Progress

**Feature Branch**: `001-show-attempts-progress`

**Created**: 2026-12-23

**Status**: Draft

**Input**: User description: "Ты команда 2, команда 1 работает над спекой 001 bulls and cows progress. Твоя задача добавить после каждой попытки вывод сколько попыток осталось и прогресс(то что реализует команда 1)"

## User Scenarios & Testing (mandatory)

### User Story 1 - See attempts left after valid guess (Priority: P1)

As a player making a valid guess that does not end the game, I see how many attempts remain and the current progress after my guess.

**Why this priority**: Communicates immediate feedback and remaining opportunity to win; core to pacing and user understanding.

**Independent Test**: Start a game with a known attempts limit. Make a valid, non-winning guess. Verify output includes the progress line from team 1 and a line with remaining attempts. No victory/defeat lines appear.

**Acceptance Scenarios**:

1. Given a running game with remaining attempts > 1, When the user submits a valid, non-winning guess, Then output shows: first the result line with bulls and cows (team 1), then a line "Осталось попыток: {remaining}" with an updated remaining value, then the next prompt.
2. Given the first valid guess, When it is non-winning, Then remaining attempts reflect the decremented count from the configured maximum and are displayed as specified.

---

### User Story 2 - No penalty or attempts line for invalid input (Priority: P2)

As a player who enters an invalid guess, I am told the input requirement, and attempts remaining are neither decremented nor displayed.

**Why this priority**: Aligns with constitution principle that only valid guesses count; avoids confusion from showing unchanged counts after invalid input.

**Independent Test**: Submit an invalid guess (wrong length or repeated digits). Verify the invalid input message appears, no attempts-remaining line is printed, and the remaining counter stays the same on the next valid guess.

**Acceptance Scenarios**:

1. Given an invalid guess, When it is rejected, Then only the invalid guess message is printed and no attempts change is visible nor reported.

---

### User Story 3 - Terminal states suppress attempts line (Priority: P3)

As a player who either wins or exhausts attempts, I see only the terminal message (victory or defeat) without an additional attempts-remaining line.

**Why this priority**: Reduces redundancy and ensures clarity at game end.

**Independent Test**: Force a win on a valid guess or reach the final allowed valid guess without winning. Verify only the victory or defeat message is printed after the result, and no attempts-remaining line appears at 0 remaining or after a win.

**Acceptance Scenarios**:

1. Given a winning valid guess, When the result is computed, Then only the victory message follows (no attempts-remaining line), and the game ends.
2. Given the last allowed valid non-winning guess, When the result is computed, Then defeat is announced immediately after the result line with no attempts-remaining line.

---

### Edge Cases

- After a valid guess leaving exactly 1 remaining attempt, the attempts line must show "Осталось попыток: 1" and then prompt.
- Back-to-back invalid guesses never decrement remaining attempts and never print the attempts line.
- If a user wins before consuming all attempts, no attempts line is printed for that winning turn.

## Requirements (mandatory)

### Functional Requirements

- FR-001: After each valid, non-terminal guess, the system MUST print the bulls/cows progress line defined by team 1 followed immediately by a separate line showing remaining attempts in Russian: "Осталось попыток: {remaining}\n".
- FR-002: The remaining attempts value MUST decrement only on valid guesses and MUST reflect the count after applying the current guess.
- FR-003: For invalid guesses (wrong length, non-unique digits, non-numeric), the system MUST NOT decrement remaining attempts and MUST NOT print the attempts-remaining line.
- FR-004: On a winning guess, the system MUST print only the victory message next (as per the constitution) and MUST NOT print the attempts-remaining line for that turn.
- FR-005: On the final allowed valid non-winning guess, the system MUST print the result line and then the defeat message (as per the constitution) with no attempts-remaining line.
- FR-006: Output order for a valid, non-terminal guess MUST be exactly:
  1) result line: "  Быки: {bulls}, Коровы: {cows}\n"; 2) attempts line: "Осталось попыток: {remaining}\n"; 3) prompt: "Ваш вариант: ".
- FR-007: All strings MUST conform to the Unified Text Output Standard: exact phrasing, spacing, punctuation, and newline behavior; language is Russian; stdout only.

### Key Entities

- Game Session: tracks attempts_limit, attempts_used, attempts_remaining, secret, and game state (active, won, lost).
- Guess Turn: encapsulates input validity, bulls, cows, and whether it is terminal (win/lose) or non-terminal.

## Success Criteria (mandatory)

### Measurable Outcomes

- SC-001: In 100% of valid, non-terminal guesses, output includes the attempts-remaining line with the correct value immediately after the result line.
- SC-002: In 100% of invalid guesses, no attempts-remaining line is printed and remaining attempts are unchanged on the next valid guess.
- SC-003: In 100% of terminal turns (win or loss), no attempts-remaining line is printed; only the appropriate terminal message follows per the constitution.
- SC-004: Usability check with 5 users shows 80% or higher self-reported understanding of how many attempts remain after any non-terminal valid guess.

## Assumptions

- The total attempts limit is already defined by the existing game configuration; this feature reports and decrements it as currently implemented.
- Team 1 provides the progress result line (bulls/cows) exactly as specified in the constitution; this feature does not change that line.
- Only valid guesses count toward the attempt limit, per the constitution; invalid input does not decrement attempts and should not display remaining attempts.
- Terminal messages (victory/defeat) remain exactly as defined in the constitution and conclude the game for that turn without additional status lines.
