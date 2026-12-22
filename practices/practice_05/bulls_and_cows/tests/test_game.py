import pytest

from game import generate_secret, count_bulls_and_cows, is_valid_guess


# ---------- generate_secret ----------

def test_generate_secret_length():
    assert len(generate_secret(1)) == 1
    assert len(generate_secret(4)) == 4
    assert len(generate_secret(10)) == 10


def test_generate_secret_unique_digits():
    for _ in range(200):
        assert len(set(generate_secret(4))) == 4


def test_generate_secret_no_leading_zero():
    for _ in range(200):
        assert generate_secret(4)[0] != "0"


@pytest.mark.parametrize("bad_length", [0, -1, 11, 100])
def test_generate_secret_invalid_length(bad_length):
    with pytest.raises(ValueError):
        generate_secret(bad_length)


# ---------- count_bulls_and_cows ----------

def test_all_bulls():
    assert count_bulls_and_cows("1234", "1234") == (4, 0)


def test_no_matches():
    assert count_bulls_and_cows("1234", "5678") == (0, 0)


def test_bulls_and_cows_mixed():
    assert count_bulls_and_cows("1234", "1243") == (2, 2)
    assert count_bulls_and_cows("1234", "1324") == (2, 2)


def test_only_cows():
    assert count_bulls_and_cows("1234", "4321") == (0, 4)
    assert count_bulls_and_cows("1234", "2143") == (0, 4)


def test_duplicates_in_guess():
    # секрет "1234", угадали "1123": быков 1 ("1"), коров 2 ("2","3")
    assert count_bulls_and_cows("1234", "1123") == (1, 2)


def test_length_mismatch():
    with pytest.raises(ValueError):
        count_bulls_and_cows("1234", "123")


# ---------- is_valid_guess ----------

@pytest.mark.parametrize("guess", ["0123", "1234", "9876"])
def test_is_valid_guess_true(guess):
    assert is_valid_guess(guess, 4) is True


@pytest.mark.parametrize("guess", ["123", "12345", "1123", "12a4", ""])
def test_is_valid_guess_false(guess):
    assert is_valid_guess(guess, 4) is False