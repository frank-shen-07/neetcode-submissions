"""Autotests for 031. Search in Rotated Sorted Array, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'search'
SPEC = {}
CASES = [([[3, 4, 5, 6, 1, 2], 1], 4), ([[3, 5, 6, 0, 1, 2], 4], -1)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single-found', [[1], 1], 0),
 ('single-missing', [[1], 0], -1),
 ('two-found', [[3, 1], 1], 1),
 ('two-missing', [[3, 1], 2], -1),
 ('not-rotated', [[1, 2, 3, 4], 4], 3),
 ('in-left-part', [[4, 5, 6, 7, 0, 1, 2], 5], 1),
 ('in-right-part', [[4, 5, 6, 7, 0, 1, 2], 1], 5),
 ('pivot', [[4, 5, 6, 7, 0, 1, 2], 0], 4),
 ('random1', [[21, 24, 25, 26, 27, -28, -13, -10, -7, 5, 6, 10], 23], -1),
 ('random2', [[-27, -19, 0, 22, 27, -30], -30], 5),
 ('random3', [[14, 15, 18, 23, 25, -30, -28, -17, 6, 9], 18], 2),
 ('random4', [[6, 7, 10, 15, -24, -20, -8, -4, 0], -20], 5),
 ('random5', [[23, -27, -23, -15, -13, -7, -1, 20], -15], 3),
 ('random6', [[12, 20, -23, -18, -17, -12], -17], 4),
 ('random7', [[0, 2, 8, 16, -2], -15], -1),
 ('random8', [[-7, 10, -21, -9], -9], 3),
 ('random9', [[-17, 12, 14], 6], -1),
 ('random10', [[-17, -3, 17, 27, -21], 17], 2)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [list(range(70000, 100000)) + list(range(70000)), 69999], 99999),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
