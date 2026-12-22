# Data Model: Show Attempts Progress

## Entities

### Game Session
- attempts_limit: integer > 0
- attempts_used: integer ≥ 0
- attempts_remaining: computed = attempts_limit - attempts_used
- secret: string of unique digits, length N, first digit not '0'
- state: enum { active, won, lost }

Validation rules:
- Only valid guesses increment attempts_used.
- When attempts_used == attempts_limit and state != won → state becomes lost.

### Guess Turn
- input: string (raw user input)
- is_valid: boolean
- bulls: integer ≥ 0
- cows: integer ≥ 0
- terminal: boolean (win or loss)

Rules:
- terminal is true if bulls == N (win) or attempts_used == attempts_limit after applying a valid non-winning guess (loss).
