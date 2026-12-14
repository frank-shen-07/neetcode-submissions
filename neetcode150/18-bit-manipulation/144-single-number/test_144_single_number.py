"""Autotests for 144. Single Number, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'singleNumber'
SPEC = {}
CASES = [([[3, 2, 3]], 2), ([[7, 6, 6, 7, 8]], 8)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[1]], 1),
 ('negative', [[-4, 2, 2]], -4),
 ('zero', [[0, 5, 5]], 0),
 ('at-end', [[1, 1, 2, 2, 3]], 3),
 ('random1', [[-12, -9, 11, 11, -9, 15, 15, -12, 10]], 10),
 ('random2', [[9, 18, 17, 9, 18, 17, -16]], -16),
 ('random3', [[4, -2, -15, 4, 9, 15, 15, 9, -1, -15, -1]], -2),
 ('random4', [[-15, -15, -18]], -18),
 ('random5', [[10, 10, -8, 15, -8, -4, 15]], -4),
 ('random6', [[-13, -10, -8, -8, -13, -7, -10, -9, -9, -4, 19, -4, -7]], 19),
 ('random7', [[17, -8, 16, -11, -2, -8, -17, -4, 17, 16, -17, -2, -4]], -11),
 ('random8', [[3]], 3),
 ('random9', [[-4]], -4),
 ('random10', [[14, 6, -16, -14, 6, -2, -16, 14, -2, 1, -18, -18, -14]], 1)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [list(range(1, 15000)) + list(range(1, 15000)) + [-7]], -7),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
