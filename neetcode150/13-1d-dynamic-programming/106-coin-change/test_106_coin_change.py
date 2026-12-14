"""Autotests for 106. Coin Change, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'coinChange'
SPEC = {}
CASES = [([[1, 5, 10], 12], 3), ([[2], 3], -1), ([[1], 0], 0)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('amount-zero', [[5], 0], 0),
 ('single-coin-exact', [[3], 9], 3),
 ('greedy-fails', [[1, 3, 4], 6], 2),
 ('impossible', [[2, 4], 7], -1),
 ('big-coin', [[2147483647], 2], -1),
 ('classic', [[1, 2, 5], 11], 3),
 ('random1', [[7, 6, 1, 8], 13], 2),
 ('random2', [[4], 7], -1),
 ('random3', [[3], 18], 6),
 ('random4', [[2], 15], -1),
 ('random5', [[8, 9, 7, 1], 26], 3),
 ('random6', [[2, 13], 3], -1),
 ('random7', [[3, 9, 7], 1], -1),
 ('random8', [[5], 20], 4),
 ('random9', [[3, 4], 21], 6),
 ('random10', [[1, 11], 3], 3)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [[186, 419, 83, 408], 6249], 20),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
