"""Autotests for 100. Min Cost Climbing Stairs, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, rand_ints, run_solution

METHOD = 'minCostClimbingStairs'
SPEC = {}
CASES = [([[1, 2, 3]], 2), ([[1, 2, 1, 2, 1, 1, 1]], 4)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('two-steps', [[10, 15]], 10),
 ('all-zero', [[0, 0, 0, 0]], 0),
 ('all-same', [[5, 5, 5, 5, 5]], 10),
 ('expensive-middle', [[1, 100, 1, 100, 1]], 3),
 ('classic', [[1, 100, 1, 1, 1, 100, 1, 1, 100, 1]], 6),
 ('random1', [[7, 16]], 7),
 ('random2', [[1, 13, 4, 16]], 5),
 ('random3', [[6, 19, 1, 17, 19]], 24),
 ('random4', [[1, 15, 18, 7, 17, 1, 11, 12]], 34),
 ('random5', [[15, 15, 4, 8, 5, 4]], 24),
 ('random6', [[18, 9, 16, 16, 19, 13, 6, 18, 0]], 44),
 ('random7', [[3, 8, 8, 1, 5, 2, 15, 9, 8, 6]], 26),
 ('random8', [[6, 3, 13, 5, 11, 11]], 19),
 ('random9', [[18, 17, 2, 19, 6]], 25),
 ('random10', [[17, 7, 2, 13]], 9)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [rand_ints(1000, 0, 999, 100)], 198755),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
