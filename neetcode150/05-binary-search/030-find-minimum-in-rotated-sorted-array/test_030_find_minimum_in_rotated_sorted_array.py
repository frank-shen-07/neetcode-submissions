"""Autotests for 030. Find Minimum in Rotated Sorted Array, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'findMin'
SPEC = {}
CASES = [([[3, 4, 5, 6, 1, 2]], 1), ([[4, 5, 0, 1, 2, 3]], 0), ([[4, 5, 6, 7]], 4)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[1]], 1),
 ('two-rotated', [[2, 1]], 1),
 ('two-sorted', [[1, 2]], 1),
 ('not-rotated', [[1, 2, 3, 4, 5]], 1),
 ('rotated-by-one', [[5, 1, 2, 3, 4]], 1),
 ('min-last', [[2, 3, 4, 5, 1]], 1),
 ('negatives', [[0, 3, -5, -2]], -5),
 ('random1', [[-3]], -3),
 ('random2', [[-5, -2, 2, 12, 18, 23, 25, 27, -26, -21, -18]], -26),
 ('random3', [[27]], 27),
 ('random4', [[18, 23, -30]], -30),
 ('random5', [[-3, 10, 14, 29, -27, -12]], -27),
 ('random6', [[-22, -15, 18, 19, 20, 27, -28]], -28),
 ('random7', [[6, -20, -10, -8, -6, -5, -2]], -20),
 ('random8', [[22, 28, -28, -25, -20, -15, -7, -6, 9, 13, 18]], -28),
 ('random9', [[18, -30, -28, -19, -13, -10, -4, 11]], -30),
 ('random10', [[6, 11, -21, -11, -6, -1]], -21)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [list(range(70000, 100000)) + list(range(70000))], 0),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
