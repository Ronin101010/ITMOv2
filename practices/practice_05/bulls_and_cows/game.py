import random
from collections import Counter


def generate_secret(length: int = 4) -> str:
    """Генерирует секрет из `length` уникальных цифр (первая — не 0)."""
    if not 1 <= length <= 10:
        raise ValueError("Длина должна быть от 1 до 10")

    digits = list("0123456789")
    random.shuffle(digits)
    if digits[0] == "0":
        digits[0], digits[1] = digits[1], digits[0]
    return "".join(digits[:length])


def count_bulls_and_cows(secret: str, guess: str) -> tuple[int, int]:
    """Возвращает (быки, коровы). Работает даже с повторами в guess."""
    if len(secret) != len(guess):
        raise ValueError("Длины secret и guess должны совпадать")

    bulls = sum(s == g for s, g in zip(secret, guess))

    rest_secret = Counter(s for s, g in zip(secret, guess) if s != g)
    rest_guess = Counter(g for s, g in zip(secret, guess) if s != g)
    cows = sum((rest_secret & rest_guess).values())

    return bulls, cows


def is_valid_guess(guess: str, length: int = 4) -> bool:
    return (
        len(guess) == length
        and guess.isdigit()
        and len(set(guess)) == length
    )