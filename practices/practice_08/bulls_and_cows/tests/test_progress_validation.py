import pytest

from progress import progress_score


@pytest.mark.parametrize(
    "bulls,cows,N",
    [
        (-1, 0, 4),
        (0, -1, 4),
        (5, 0, 4),
        (0, 5, 4),
        (3, 2, 4),
        (0, 0, 0),
    ],
)
def test_validation_errors(bulls, cows, N):
    with pytest.raises(ValueError):
        progress_score(bulls, cows, N)
