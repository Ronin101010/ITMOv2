# Contracts: Bulls and Cows Progress Scoring

This feature exposes a single pure function to consumers (e.g., UI/output layer).

## Function Contract

- Name: progress_score
- Inputs:
  - bulls: int
  - cows: int
  - N: int (secret length)
- Output:
  - score: int (0..100)
- Errors:
  - Validation error for invalid inputs (e.g., bulls + cows > N, negatives, > N)

Notes:
- No I/O, no global state; deterministic.
- UI layer is responsible for formatting and any qualitative labels.
