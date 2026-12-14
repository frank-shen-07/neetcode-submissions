"""Autotests for 110. Partition Equal Subset Sum, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, rand_ints, run_solution

METHOD = 'canPartition'
SPEC = {}
CASES = [([[1, 2, 3, 4]], True), ([[1, 2, 3, 4, 5]], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[1]], False),
 ('two-equal', [[5, 5]], True),
 ('two-diff', [[1, 2]], False),
 ('odd-sum', [[1, 2, 4]], False),
 ('classic', [[1, 5, 11, 5]], True),
 ('even-sum-impossible', [[1, 2, 5]], False),
 ('random1', [[4, 11, 10, 2, 1, 12, 7, 5]], True),
 ('random2', [[7, 2, 9, 8, 5, 7, 10, 8, 12, 15]], False),
 ('random3', [[10, 1]], False),
 ('random4', [[15, 10, 7, 12, 11, 14, 7, 13, 2, 8]], False),
 ('random5', [[3, 13, 8, 1, 1, 6]], True),
 ('random6', [[2, 9, 2, 12, 11]], False),
 ('random7', [[15, 10, 1, 6, 6, 8, 12, 11]], False),
 ('random8', [[2, 11, 1, 8, 11]], False),
 ('random9', [[6, 3, 5, 9, 13, 9]], False),
 ('random10', [[15, 10, 10, 11]], False)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [rand_ints(200, 1, 100, 110)], False),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
