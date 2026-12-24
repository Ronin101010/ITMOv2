from math import floor


def progress_score(bulls: int, cows: int, N: int) -> int:
    """Compute integer progress percentage 0..100 from bulls/cows and secret length N.

    Rules:
    - 0 <= bulls <= N, 0 <= cows <= N, bulls + cows <= N
    - Bulls contribute more than cows; score is monotone in both
    - score(0, 0, N) == 0 and score(N, 0, N) == 100

    Raises ValueError on invalid inputs.
    """
    # Validate inputs according to data-model constraints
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

    # Weighted linear score: bulls weight 2, cows weight 1; normalize to 0..100
    numerator = 2 * bulls + cows
    denom = 2 * N

    # Half-up rounding to nearest integer percentage
    raw = (numerator * 100.0) / denom
    score = int(floor(raw + 0.5))

    # Clamp for safety due to rounding edge cases
    if score < 0:
        return 0
    if score > 100:
        return 100
    return score
