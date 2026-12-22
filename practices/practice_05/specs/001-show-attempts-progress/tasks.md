# Tasks: Show Attempts Progress

**Input**: [Design documents](./)

**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are optional; not requested explicitly, so we include only minimal validation steps within tasks. Add tests later if needed.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Ensure feature directory is active and contracts exist

- [X] T001 Update .specify/feature.json pointer to specs/001-show-attempts-progress

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Align CLI protocol docs with constitution

- [X] T002 Add attempts remaining line to contracts/cli-text-protocol.md per plan (ordering and phrasing)

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - See attempts left after valid guess (Priority: P1) 🎯 MVP

**Goal**: After each valid, non-terminal guess, print attempts remaining after the bulls/cows result, then prompt

**Independent Test**: With max_attempts=3 and a non-winning valid guess, verify output includes result → attempts line → prompt, with attempts value decremented

### Implementation for User Story 1

- [X] T003 [US1] Compute remaining attempts after valid guess in bulls_and_cows/main.py
- [X] T004 [US1] Print attempts line "Осталось попыток: {remaining}" after result, before next prompt in bulls_and_cows/main.py
- [X] T005 [US1] Preserve ordering: result → attempts → prompt; no extra blank lines in bulls_and_cows/main.py

---

## Phase 4: User Story 2 - No penalty or attempts line for invalid input (Priority: P2)

**Goal**: Invalid guesses do not decrement attempts and do not print attempts line

**Independent Test**: Submit invalid input followed by a valid guess; confirm attempts did not decrement and no attempts line printed for the invalid input

### Implementation for User Story 2

- [X] T006 [US2] Ensure invalid guess path prints only invalid message; do not print attempts line in bulls_and_cows/main.py
- [X] T007 [US2] Confirm attempts counter increments only after valid input in bulls_and_cows/main.py

---

## Phase 5: User Story 3 - Terminal states suppress attempts line (Priority: P3)

**Goal**: On victory or defeat, do not print attempts-remaining line

**Independent Test**: Force a win; verify victory message follows result without attempts line. Force final non-winning turn; verify defeat follows result without attempts line

### Implementation for User Story 3

- [X] T008 [US3] Winning turn prints victory only; no attempts line in bulls_and_cows/main.py
- [X] T009 [US3] Losing turn prints defeat only; no attempts line in bulls_and_cows/main.py

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Documentation and quickstart validation

- [X] T010 Update quickstart.md with concrete manual validation steps referencing attempts line

---

## Dependencies & Execution Order

### Phase Dependencies

- Setup → Foundational → US1 (MVP) → US2 → US3 → Polish

### User Story Dependencies

- US1 has no story dependencies
- US2 depends on US1’s attempt counter semantics
- US3 depends on US1’s output ordering

### Parallel Opportunities

- [P] None required; edits are localized to bulls_and_cows/main.py and docs. If needed, documentation tasks (T002, T010) can run in parallel with code tasks.

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete T001–T005
2. Validate manually per quickstart.md
