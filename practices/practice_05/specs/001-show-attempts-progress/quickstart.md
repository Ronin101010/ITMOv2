# Quickstart Validation: Show Attempts Progress

## Prerequisites

- Python 3.x
- pytest installed

## Run Game Manually

1. Launch the CLI:
   - python bulls_and_cows/main.py
2. Enter a valid, non-winning guess.
3. Observe output ordering:
   - "  Быки: X, Коровы: Y"
   - "Осталось попыток: {remaining}"
   - Next prompt "Ваш вариант: "

## Automated Checks

Add tests to assert:
- No attempts line after invalid input.
- Attempts line present after valid, non-terminal guesses with correct value.
- No attempts line on terminal turns (victory/defeat).

Example pattern to assert attempts lines count using capsys:

```python
import re

lines = re.findall(r"Осталось попыток:\s*\d+", out)
assert len(lines) == expected
```
