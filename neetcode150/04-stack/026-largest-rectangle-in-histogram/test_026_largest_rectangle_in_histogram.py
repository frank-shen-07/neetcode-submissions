"""Autotests for 026. Largest Rectangle In Histogram, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, rand_ints, run_solution

METHOD = 'largestRectangleArea'
SPEC = {}
CASES = [([[7, 1, 7, 2, 2, 4]], 8), ([[1, 3, 7]], 7)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[5]], 5),
 ('zero', [[0]], 0),
 ('flat', [[3, 3, 3]], 9),
 ('increasing', [[1, 2, 3, 4, 5]], 9),
 ('decreasing', [[5, 4, 3, 2, 1]], 9),
 ('valley', [[4, 0, 4]], 4),
 ('classic', [[2, 1, 5, 6, 2, 3]], 10),
 ('two', [[2, 4]], 4),
 ('random1', [[7]], 7),
 ('random2', [[6, 4, 3, 9, 6]], 15),
 ('random3', [[8, 5, 8, 8, 1, 1, 7, 10]], 20),
 ('random4', [[4, 9, 3, 4, 4, 0]], 15),
 ('random5', [[0, 10, 10, 9, 7, 5, 9, 2, 7, 2, 2, 3, 6, 5, 3]], 30),
 ('random6', [[5, 6, 5, 4, 3, 6, 2]], 18),
 ('random7', [[2, 1, 10, 7, 5, 4, 8, 9]], 24),
 ('random8', [[6, 1, 5, 9, 8]], 16),
 ('random9', [[0, 0, 9, 1, 2, 2, 7]], 9),
 ('random10', [[10, 1, 0, 0, 8, 4, 9, 4]], 16)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [rand_ints(100000, 0, 10000, 26)], 105618),
    ('large2', lambda: [list(range(100000))], 2500000000),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
