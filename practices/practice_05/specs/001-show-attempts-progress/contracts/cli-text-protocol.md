# CLI Text Protocol: Attempts Line Extension

This extends the Unified Text Output Standard with one additional line for non-terminal feedback.

## Canonical Lines

- Greeting: "Я загадал {length} уникальных цифр. Первая — не 0.\n"
- Prompt: "Ваш вариант: "
- Invalid guess: "Нужно {length} уникальных цифр.\n"
- Result: "  Быки: {bulls}, Коровы: {cows}\n"
- Attempts remaining (new): "Осталось попыток: {remaining}\n" (only after valid, non-terminal guesses)
- Victory: "Победа! Попыток: {attempts}. Загадано: {secret}\n"
- Defeat: "Попытки закончились. Загаданное число: {secret}\n"

## Ordering

Valid, non-terminal turn:
1. Result → 2. Attempts remaining → 3. Prompt

Invalid input turn:
1. Invalid message → 2. Prompt

Terminal turn (win):
1. Result → 2. Victory

Terminal turn (loss):
1. Result → 2. Defeat

## Notes

- No ANSI colors or extra blank lines. UTF-8 text.
- Punctuation and spacing must match exactly.
