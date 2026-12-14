"""Autotests for 113. Best Time to Buy and Sell Stock with Cooldown, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, rand_ints, run_solution

METHOD = 'maxProfit'
SPEC = {}
CASES = [([[1, 3, 4, 0, 4]], 6), ([[1]], 0)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('two-up', [[1, 2]], 1),
 ('decreasing', [[5, 4, 3, 2, 1]], 0),
 ('flat', [[3, 3, 3]], 0),
 ('increasing', [[1, 2, 3, 4, 5]], 4),
 ('classic', [[1, 2, 3, 0, 2]], 3),
 ('random1', [[1]], 0),
 ('random2', [[2, 3, 0, 5]], 5),
 ('random3', [[1, 2]], 1),
 ('random4', [[13, 1, 3, 2, 2, 3, 8, 0, 4, 8]], 12),
 ('random5', [[11, 10, 10]], 0),
 ('random6', [[4, 1, 11, 0, 4]], 10),
 ('random7', [[3]], 0),
 ('random8', [[14, 7, 10, 11]], 4),
 ('random9', [[2, 7, 13, 9, 0, 14, 3]], 25),
 ('random10', [[3, 10, 3, 13, 8, 1, 4, 15]], 24)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [rand_ints(5000, 0, 1000, 113)], 652044),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
