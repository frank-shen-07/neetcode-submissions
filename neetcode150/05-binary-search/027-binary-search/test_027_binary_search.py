"""Autotests for 027. Binary Search, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'search'
SPEC = {}
CASES = [([[-1, 0, 2, 4, 6, 8], 4], 3), ([[-1, 0, 2, 4, 6, 8], 3], -1)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single-found', [[5], 5], 0),
 ('single-missing', [[5], -5], -1),
 ('first', [[1, 2, 3], 1], 0),
 ('last', [[1, 2, 3], 3], 2),
 ('below-range', [[1, 2, 3], 0], -1),
 ('above-range', [[1, 2, 3], 4], -1),
 ('gap', [[1, 3, 5], 2], -1),
 ('negatives', [[-9, -5, -1], -5], 1),
 ('random1', [[-23], 34], -1),
 ('random2', [[-30, -28, -27, -16, -4, 1, 2, 3, 8, 10, 14, 17, 21, 22, 27], -3], -1),
 ('random3', [[-27, -13, 0, 13, 17, 27], 27], 5),
 ('random4', [[-24, 8], -26], -1),
 ('random5', [[-30, -13, -11, -7, -5, -2, 3, 6, 7], 3], 6),
 ('random6', [[-28, -24, -21, 3, 6, 17, 18, 24], 2], -1),
 ('random7', [[-30, -21, -6, -1, 4], 5], -1),
 ('random8', [[-28, -24, -22, -20, -6, -2, 8, 10, 13, 17, 19, 20, 28], -17], -1),
 ('random9', [[-23, 0], -23], 0),
 ('random10', [[-29, -28, -25, -23, 4, 12, 16, 29], -29], 0)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [list(range(-50000, 50000)), 49999], 99999),
    ('large2', lambda: [list(range(0, 200000, 2)), 77777], -1),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
