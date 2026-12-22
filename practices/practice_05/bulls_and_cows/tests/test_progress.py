import pytest

from progress import progress_score


def test_key_points_zero_and_full_match():
    assert progress_score(0, 0, 4) == 0
    assert progress_score(4, 0, 4) == 100


def test_bulls_stronger_than_cows():
    s1 = progress_score(1, 0, 4)
    s2 = progress_score(0, 1, 4)
    assert s1 > s2


def test_monotonic_in_cows_with_fixed_bulls():
    s0 = progress_score(1, 0, 4)
    s1 = progress_score(1, 1, 4)
    assert s1 >= s0


def test_cross_N_consistency_halfway():
    # Half progress should be comparable across N values
    s4 = progress_score(2, 0, 4)
    s6 = progress_score(3, 0, 6)
    assert s4 == s6 == 50


def test_all_cows_less_than_almost_all_bulls():
    # (0, N-1) should be less than (N-1, 0)
    N = 4
    s_all_cows = progress_score(0, N - 1, N)
    s_almost_bulls = progress_score(N - 1, 0, N)
    assert s_all_cows < s_almost_bulls
