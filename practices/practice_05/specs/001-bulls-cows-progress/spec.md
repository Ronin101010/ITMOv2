# Feature Specification: Bulls and Cows Progress Scoring

**Feature Branch**: `001-bulls-cows-progress`

**Created**: 2026-12-23

**Status**: Draft

**Input**: User description: "фича bulls and cows - счётчик прогресса. требование - придумать функцию оценки текущего процесса угадывания, которая будет зависеть от количества текущего количества быков и коров. не пиши код."

## Clarifications

### Session 2026-12-23

- Q: What should be the output scale for the progress score? → A: Integer percentage 0–100.
- Q: Is secret length N fixed or variable per game instance? → A: Variable N per game.
- Q: Should qualitative labels be included as part of this feature? → A: Numeric score only.

## User Scenarios & Testing (mandatory)

### User Story 1 - See Progress After Each Guess (Priority: P1)

As a player, after each guess I want to see a progress score that reflects how close I am to the secret number based on the numbers of bulls and cows, so that I understand whether I am getting closer.

**Why this priority**: This is the core user value of the feature: immediate, interpretable feedback on guessing progress.

**Independent Test**: Provide only (bulls, cows, secret_length) as inputs and verify the returned score satisfies defined constraints and key points (0% at 0 bulls/0 cows; 100% at all bulls; more bulls yields higher score than more cows when totals are comparable).

**Acceptance Scenarios**:

1. Given secret_length N and result (bulls=0, cows=0), When the score is computed, Then the score is 0%.
2. Given secret_length N and result (bulls=N, cows=0), When the score is computed, Then the score is 100%.
3. Given the same N, When comparing (bulls=1, cows=0) versus (bulls=0, cows=1), Then the former has a strictly higher score than the latter.
4. Given the same N and the same bulls, When cows increase by 1, Then the score does not decrease.

---

### User Story 2 - Consistent Across Game Variants (Priority: P2)

As a player, I want the progress score to be normalized by the secret length so that scores are comparable across game variants (e.g., 4-digit vs 6-digit), and 100% always means a complete correct guess.

**Why this priority**: Many implementations vary the secret length; without normalization the score becomes misleading.

**Independent Test**: For different N values, apply the score function; verify key points remain consistent (0 at no information, 100 at full match) and relative ordering stays intuitive.

**Acceptance Scenarios**:

1. Given N=4 and N=6, When bulls=N for either, Then the score is 100% in both cases.
2. Given N=6 with (bulls=3, cows=0) and N=4 with (bulls=2, cows=0), When scores are computed, Then both represent “halfway” or better progress and the 6-digit case is not inflated solely due to larger N.

---

### User Story 3 - Clear Handling of Invalid Inputs (Priority: P3)

As a system, when invalid input is provided (e.g., bulls+cows > N, negative counts), I want to respond with a clear validation error so that downstream logic can handle it predictably.

**Why this priority**: Prevents confusing scores and ensures robustness.

**Independent Test**: Supply invalid (bulls, cows, N) combinations and verify the response indicates validation failure with a human-readable reason.

**Acceptance Scenarios**:

1. Given N=4 and (bulls=3, cows=2), When the score is requested, Then the system returns a validation error indicating counts exceed N.
2. Given N=4 and (bulls=-1, cows=1), When the score is requested, Then the system returns a validation error indicating negative counts are not allowed.

---

### Edge Cases

- Zero-information guess: (bulls=0, cows=0) -> score is exactly 0%.
- Full match: (bulls=N, cows=0) -> score is exactly 100%.
- All cows, no bulls: (bulls=0, cows=N-1) should yield a high score, but strictly less than any state with bulls=N-1.
- Boundary totals: inputs where bulls+cows equals N.
- Invalid combinations: bulls+cows > N; any negative; any value > N.

## Requirements (mandatory)

### Functional Requirements

- FR-001: The system MUST compute a progress score after each guess using only the reported counts of bulls and cows and the secret length N.
- FR-002: The score MUST be normalized to a consistent scale with clear bounds such that 0 represents no progress and 100 represents a complete correct guess. Output is an integer percentage in the inclusive range 0–100.
- FR-003: Key points MUST be satisfied: score(0 bulls, 0 cows) = 0; score(N bulls, 0 cows) = 100.
- FR-004: Monotonicity MUST hold: increasing bulls or cows (within valid ranges) MUST NOT decrease the score; for the same total hits (bulls+cows), a higher number of bulls MUST yield a strictly higher score than a lower number of bulls.
- FR-005: The function MUST be order-invariant: only counts matter; the positions of cows relative to bulls do not affect the score beyond what bulls and cows already encode.
- FR-006: Inputs MUST be validated: bulls, cows, and N are integers; 0 ≤ bulls ≤ N; 0 ≤ cows ≤ N; bulls + cows ≤ N. On violation, return a validation error (no score).
- FR-007: The score MUST be comparable across different secret lengths (N), ensuring consistent interpretation across variants. N is variable per game instance and provided to the function per evaluation.
- FR-008: The function MUST be deterministic: the same (bulls, cows, N) yields the same score across runs and platforms.
- FR-009: The function MUST return only the numeric score (integer 0–100). Any qualitative labeling or UI presentation is explicitly out of scope and handled by the output/UI layer.
- FR-010: The scoring logic MUST be provided as a pure function with no I/O or global state so other teams can call it from main/UI code.

### Key Entities (data involved)

- GuessFeedback: Represents the outcome of a guess with attributes: bulls (int), cows (int), secret_length N (int). Constraints: 0 ≤ bulls, cows ≤ N and bulls + cows ≤ N.
- ProgressScore: Represents the computed progress with attributes: value (integer percentage 0–100).

## Success Criteria (mandatory)

### Measurable Outcomes

- SC-001: For a comprehensive test set covering all valid (bulls, cows) combinations for N ∈ {4, 6}, 100% of evaluations produce scores within the defined bounds and satisfy key points (0% at 0/0; 100% at N bulls).
- SC-002: For any fixed N and any two valid outcomes with the same total (bulls+cows), at least 95% of randomly sampled pairs obey strict ordering in favor of higher bulls, with 0 violations in the official test set.
- SC-003: For any fixed bulls, increasing cows by 1 never reduces the score across the official test set (0 violations).
- SC-004: In a moderated usability check with at least 10 players, at least 80% correctly interpret that the score reflects closeness to the solution after a short explanation (no mention of implementation details).

## Assumptions

- N is variable per game instance; classic mode often uses N=4, but the function accepts any supported N provided by the caller.
- The function returns an integer percentage on a 0–100 scale; UI formatting is handled elsewhere.
- The function depends only on current bulls and cows (and N) and does not consider attempt count or history.
- Bulls are more informative than cows in indicating closeness; the function’s design reflects this via stronger contribution from bulls.
- Upstream game logic correctly computes bulls and cows; this feature does not re-derive those counts.
- UI messages, labels, and any qualitative bands are out of scope and owned by the UI/output team.
