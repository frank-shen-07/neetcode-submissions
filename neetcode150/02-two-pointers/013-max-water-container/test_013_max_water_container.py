"""Autotests for 013. Container With Most Water, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, rand_ints, run_solution

METHOD = 'maxArea'
SPEC = {}
CASES = [([[1, 7, 2, 5, 4, 7, 3, 6]], 36), ([[2, 2, 2]], 4)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('two-bars', [[1, 1]], 1),
 ('zeros', [[0, 0, 0]], 0),
 ('increasing', [[1, 2, 3, 4, 5]], 6),
 ('decreasing', [[5, 4, 3, 2, 1]], 6),
 ('tall-middle', [[1, 100, 100, 1]], 100),
 ('ends-tall', [[10, 1, 1, 1, 10]], 40),
 ('one-zero', [[0, 5]], 0),
 ('random1', [[8, 5, 18, 18, 0, 12, 1, 12, 7]], 60),
 ('random2', [[0, 20, 10, 2, 19, 14]], 57),
 ('random3', [[10, 2, 6, 8, 9, 5, 12, 11, 10, 20, 6, 3]], 90),
 ('random4', [[4, 12, 3, 13, 3, 12, 15, 16, 5, 2, 20, 9]], 108),
 ('random5', [[9, 19, 6, 0, 9, 16, 16]], 80),
 ('random6', [[15, 14, 16, 2, 10, 8, 8]], 48),
 ('random7', [[15, 15, 13, 2, 20, 9, 9, 5]], 60),
 ('random8', [[8, 4, 11, 0, 7, 17, 13]], 48),
 ('random9', [[13, 17, 2, 5]], 15),
 ('random10', [[17, 10, 9, 2, 9, 6, 7, 20, 11, 9, 3]], 119)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [rand_ints(100000, 0, 10000, 13)], 994587308),
    ('large2', lambda: [list(range(1, 100001))], 2500000000),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
