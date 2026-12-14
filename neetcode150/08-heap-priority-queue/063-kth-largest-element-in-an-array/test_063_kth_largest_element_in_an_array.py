"""Autotests for 063. Kth Largest Element in an Array, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, rand_ints, run_solution

METHOD = 'findKthLargest'
SPEC = {}
CASES = [([[2, 3, 1, 5, 4], 2], 4), ([[2, 3, 1, 1, 5, 5, 4], 3], 4)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[1], 1], 1),
 ('duplicates', [[3, 3, 3], 2], 3),
 ('k-equals-n', [[5, 2, 9], 3], 2),
 ('negatives', [[-1, -5, -3], 1], -1),
 ('classic', [[3, 2, 3, 1, 2, 4, 5, 5, 6], 4], 4),
 ('random1', [[-6, 7, 2, 7], 2], 7),
 ('random2', [[1, 2, 0, 10, 8, 2, 1, -7, 7, -9], 1], 10),
 ('random3', [[-4, 5, 5, -1, 1, 7, 3, -4, -9, -6, -2, -4, -7, 3], 4], 3),
 ('random4', [[4, 9, 3, -7, -8, 7], 1], 9),
 ('random5', [[-8, 7, -9, 4, -10, 6, -8, -2, 0, -2, 7, 0, -1], 13], -10),
 ('random6', [[-7, -7, -1, 5, -5, -4, -10, 7, -10, 7, -10, -8, -4, -2], 10], -7),
 ('random7', [[9, -3, 4], 2], 4),
 ('random8', [[4, 0, -2], 1], 4),
 ('random9', [[-9, 0, 3, -4, -3, 1, 2, 0, -8, 6, 4], 11], -9),
 ('random10', [[4, 8, 6, 7, -1, -5, -4, 7, 8, -6, -9, 2, 7], 12], -6)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [rand_ints(100000, -10**4, 10**4, 63), 50000], -25),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
