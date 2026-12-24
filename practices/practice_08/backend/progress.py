from __future__ import annotations

from math import floor


def progress_score(bulls: int, cows: int, N: int) -> int:
    if not isinstance(bulls, int) or not isinstance(cows, int) or not isinstance(N, int):
        raise ValueError("bulls, cows, N must be integers")
    if N < 1:
        raise ValueError("N must be >= 1")
    if bulls < 0 or cows < 0:
        raise ValueError("bulls and cows must be >= 0")
    if bulls > N or cows > N:
        raise ValueError("bulls and cows must be <= N")
    if bulls + cows > N:
        raise ValueError("bulls + cows must be <= N")

    numerator = 2 * bulls + cows
    denom = 2 * N
    raw = (numerator * 100.0) / denom
    score = int(floor(raw + 0.5))
    if score < 0:
        return 0
    if score > 100:
        return 100
    return score
