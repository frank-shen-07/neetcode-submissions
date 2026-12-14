"""Autotests for 101. House Robber, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, rand_ints, run_solution

METHOD = 'rob'
SPEC = {}
CASES = [([[1, 1, 3, 3]], 4), ([[2, 9, 8, 3, 6]], 16)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[5]], 5),
 ('two', [[1, 9]], 9),
 ('all-zero', [[0, 0, 0]], 0),
 ('skip-two', [[2, 1, 1, 2]], 4),
 ('increasing', [[1, 2, 3, 4, 5]], 9),
 ('random1', [[13, 11, 6, 5, 5, 4]], 24),
 ('random2', [[17, 4, 19, 12, 4, 7, 9, 3, 12, 16, 8]], 69),
 ('random3', [[16, 6, 6, 9, 1, 9, 1, 16, 19, 19]], 69),
 ('random4', [[19, 0, 20, 13, 6, 6]], 45),
 ('random5', [[0, 2]], 2),
 ('random6', [[9, 13, 4, 3, 17, 18, 14, 7, 18, 10, 14, 14]], 76),
 ('random7', [[4, 1, 0]], 4),
 ('random8', [[9, 11, 17, 9, 17, 8, 9, 4]], 52),
 ('random9', [[14, 15, 18, 11, 13, 3, 10]], 55),
 ('random10', [[12, 18, 16, 19, 6, 19, 12, 9, 0]], 65)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [rand_ints(100, 0, 400, 101)], 12147),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
