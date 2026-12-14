"""Autotests for 115. Target Sum, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, rand_ints, run_solution

METHOD = 'findTargetSumWays'
SPEC = {}
CASES = [([[2, 2, 2], 2], 3)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single-plus', [[1], 1], 1),
 ('single-minus', [[1], -1], 1),
 ('zeros', [[0, 0, 0], 0], 8),
 ('unreachable', [[1, 2], 4], 0),
 ('classic', [[1, 1, 1, 1, 1], 3], 5),
 ('with-zero', [[0, 1], 1], 2),
 ('random1', [[2, 0, 0, 1, 5], 4], 4),
 ('random2', [[4, 0, 4, 5, 0], -2], 0),
 ('random3', [[1, 4, 6, 4, 0, 6, 2, 4, 0, 1], 8], 56),
 ('random4', [[0, 5, 3, 2, 2, 1, 2], 2], 0),
 ('random5', [[0, 3], -3], 2),
 ('random6', [[0, 3, 0], -6], 0),
 ('random7', [[6, 4, 2, 2, 6, 1, 3, 0, 3, 6], 7], 52),
 ('random8', [[0, 5, 5, 3], 6], 0),
 ('random9', [[0, 1, 3, 5, 2, 6], 6], 0),
 ('random10', [[3, 6, 3, 4], -3], 0)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [rand_ints(20, 0, 50, 115), 7], 0),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
