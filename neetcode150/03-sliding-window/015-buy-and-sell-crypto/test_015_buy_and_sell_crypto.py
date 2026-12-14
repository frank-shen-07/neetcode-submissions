"""Autotests for 015. Best Time to Buy and Sell Stock, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, rand_ints, run_solution

METHOD = 'maxProfit'
SPEC = {}
CASES = [([[10, 1, 5, 6, 7, 1]], 6), ([[10, 8, 7, 5, 2]], 0)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single-day', [[5]], 0),
 ('two-up', [[1, 5]], 4),
 ('two-down', [[5, 1]], 0),
 ('flat', [[3, 3, 3]], 0),
 ('min-after-max', [[2, 9, 1, 3]], 7),
 ('min-at-end', [[3, 2, 6, 5, 0, 3]], 4),
 ('zeros', [[0, 0, 1]], 1),
 ('random1', [[9, 15]], 6),
 ('random2', [[12, 8, 13, 18, 9, 15, 19, 0, 18]], 18),
 ('random3', [[3, 13, 15, 13, 16, 10, 20, 20, 7, 7, 9, 1, 7, 19, 12]], 18),
 ('random4', [[3, 2, 8, 13, 9, 18, 14, 17, 18, 8]], 16),
 ('random5', [[18, 6, 13, 4, 3, 0]], 7),
 ('random6', [[16, 16, 0]], 0),
 ('random7', [[12, 0, 2, 7, 7, 7, 1]], 7),
 ('random8', [[15, 4, 2, 15, 6, 12, 15, 12, 18, 19, 10, 4, 17]], 17),
 ('random9', [[13, 16, 19, 1, 17, 13, 7, 1, 0, 10, 17, 4, 20, 16, 13]], 20),
 ('random10', [[19, 1, 5, 4, 5, 5, 8]], 7)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [rand_ints(100000, 0, 10000, 15)], 10000),
    ('large2', lambda: [list(range(100000, 0, -1))], 0),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
