"""Autotests for 011. Two Integer Sum II, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'twoSum'
SPEC = {}
CASES = [([[1, 2, 3, 4], 3], [1, 2])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('two-elements', [[1, 2], 3], [1, 2]),
 ('negatives', [[-5, -3, -1], -8], [1, 2]),
 ('zero', [[-1, 0, 1], 0], [1, 3]),
 ('ends', [[1, 2, 4, 5, 9, 20], 21], [1, 6]),
 ('duplicates', [[2, 2, 3], 4], [1, 2]),
 ('first-two', [[1, 2, 10, 20], 3], [1, 2]),
 ('last-two', [[1, 2, 10, 20], 30], [3, 4]),
 ('random1', [[-29, -19, -14, -5, -4, -2, 12], 10], [6, 7]),
 ('random2', [[-23, -19, -14, -12, -1, 2, 12, 22, 30], -7], [2, 7]),
 ('random3', [[-25, -17, -8, -3, 0, 6, 22], -28], [1, 4]),
 ('random4', [[-30, -13, 4, 13], -9], [2, 3]),
 ('random5', [[-14, -2, 29], -16], [1, 2]),
 ('random6', [[-25, -22, -21, -18, -4, 1, 15, 16, 19], 15], [5, 9]),
 ('random7', [[-24, 2, 18, 24], 26], [2, 4]),
 ('random8', [[-20, -19], -39], [1, 2]),
 ('random9', [[-22, -20, -19, -11, 18], 7], [4, 5]),
 ('random10', [[-25, 15, 19], -6], [1, 3])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [list(range(1, 200001)), 399999], [199999, 200000]),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
