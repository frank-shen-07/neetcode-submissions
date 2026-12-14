"""Autotests for 109. Longest Increasing Subsequence, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, rand_ints, run_solution

METHOD = 'lengthOfLIS'
SPEC = {}
CASES = [([[9, 1, 4, 2, 3, 3, 7]], 4), ([[0, 3, 1, 3, 2, 3]], 4)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[5]], 1),
 ('all-same', [[7, 7, 7, 7]], 1),
 ('increasing', [[1, 2, 3, 4]], 4),
 ('decreasing', [[4, 3, 2, 1]], 1),
 ('negatives', [[-3, -1, -2, 0]], 3),
 ('classic', [[10, 9, 2, 5, 3, 7, 101, 18]], 4),
 ('random1', [[-3, 10, -3, -5, -3, 1, 6]], 4),
 ('random2', [[-3, -4, 8, 9]], 3),
 ('random3', [[8, 1, 6, 10]], 3),
 ('random4', [[-5, 0, -2, 2, -1, 10, 1, 5, 9]], 6),
 ('random5', [[0, -3, 1]], 2),
 ('random6', [[7]], 1),
 ('random7', [[2, 5, -4, -2, 2, 5]], 4),
 ('random8', [[-1, 0, -4, 6, 7, -1]], 4),
 ('random9', [[10, 0, -3, -5]], 1),
 ('random10', [[4, 3, 7, 3, -1, 4]], 2)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [rand_ints(2500, -10**4, 10**4, 109)], 90),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
