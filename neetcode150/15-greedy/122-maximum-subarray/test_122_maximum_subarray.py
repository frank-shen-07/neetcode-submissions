"""Autotests for 122. Maximum Subarray, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, rand_ints, run_solution

METHOD = 'maxSubArray'
SPEC = {}
CASES = [([[2, -3, 4, -2, 2, 1, -1, 4]], 8), ([[-1]], -1)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[5]], 5),
 ('all-negative', [[-3, -1, -2]], -1),
 ('all-positive', [[1, 2, 3]], 6),
 ('zeros', [[0, -1, 0]], 0),
 ('classic', [[-2, 1, -3, 4, -1, 2, 1, -5, 4]], 6),
 ('random1', [[9, -9, 10, -2, 0, 9, 9, 8]], 34),
 ('random2', [[-6, -4, 3, -5, -8, -7, 10, -3, 1, -4, 3, -4, -5, -4]], 10),
 ('random3', [[3, 4, 6, -7, 5, -1, -6, -10, -7, 4, -9]], 13),
 ('random4', [[0, -3, -4, 9, 8, 8, -4, -4, -5, -2, -4, -7, 4, 2, 4]], 25),
 ('random5', [[-2, 9, 9, -9, -3, -7, -6, -7, -10, 5]], 18),
 ('random6', [[5, 10, 0, 7, 3, 1, 0, -7, -7, 2]], 26),
 ('random7', [[-9, 6, 5, 5, 9]], 25),
 ('random8', [[10, -10, -3, -8, 1, 1, -5, -3, -1, 8]], 10),
 ('random9', [[3, 8, 10, 9, -7]], 30),
 ('random10', [[-8, 1, 7, 9]], 17)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [rand_ints(100000, -10**4, 10**4, 122)], 1736408),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
