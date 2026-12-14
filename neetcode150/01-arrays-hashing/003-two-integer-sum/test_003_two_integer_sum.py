"""Autotests for 003. Two Sum, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'twoSum'
SPEC = {}
CASES = [([[3, 4, 5, 6], 7], [0, 1]), ([[4, 5, 6], 10], [0, 2]), ([[5, 5], 10], [0, 1])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('two-elements', [[1, 2], 3], [0, 1]),
 ('negatives', [[-3, -1, -7], -10], [0, 2]),
 ('zero-target', [[-5, 2, 5], 0], [0, 2]),
 ('same-value-twice', [[3, 3], 6], [0, 1]),
 ('answer-at-ends', [[1, 9, 9, 9, 4], 5], [0, 4]),
 ('big-values', [[10000000, -9999999, 5], 1], [0, 1]),
 ('zeros', [[0, 4, 0], 0], [0, 2]),
 ('not-first-match', [[2, 7, 11, 15], 26], [2, 3]),
 ('random1', [[0, 2, -2], -2], [0, 2]),
 ('random2', [[25, -9, 7, 27, 2, 15], 40], [0, 5]),
 ('random3', [[4, -15], -11], [0, 1]),
 ('random4', [[-5, 28, -22, 24, -14, -6], 52], [1, 3]),
 ('random5', [[18, -14, -1, 22, 19], 5], [1, 4]),
 ('random6', [[7, 17, 9, 25], 16], [0, 2]),
 ('random7', [[24, -6], 18], [0, 1]),
 ('random8', [[10, -7, -21, 5, 2, 24, -3, -6, -24], 15], [0, 3]),
 ('random9', [[16, 15], 31], [0, 1]),
 ('random10', [[-9, 29], 20], [0, 1])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
