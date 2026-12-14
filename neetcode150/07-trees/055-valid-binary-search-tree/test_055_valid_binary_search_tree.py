"""Autotests for 055. Valid Binary Search Tree, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'isValidBST'
SPEC = {'args': {'0': 'tree'}}
CASES = [([[2, 1, 3]], True), ([[1, 2, 3]], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[1]], True),
 ('equal-left', [[2, 2]], False),
 ('equal-right', [[2, None, 2]], False),
 ('deep-violation', [[5, 4, 6, None, None, 3, 7]], False),
 ('left-ok', [[2, 1]], True),
 ('negatives', [[0, -1]], True),
 ('big-values', [[2147483647]], True),
 ('min-value', [[-2147483648, None, 2147483647]], True),
 ('random1', [[-14, None, 2]], True),
 ('random2', [[7, -14, 7, None, None, None, 17]], False),
 ('random3', [[-9, -12, 7, -13, None, 2, 9, None, None, None, 3, None, 19, None, 4]], True),
 ('random4', [[-15, None, -6, None, 14, 10, None, 9, None, -2]], True),
 ('random5', [[3, -1, 6, -18, None, 4, 12, -16, -6, None, None, 7, 14]], False),
 ('random6', [[7, -5, 11, -14, 0, None, None, -15, None, -2]], True),
 ('random7', [[12, -15]], True),
 ('random8', [[6, -10, 9, -17, 4, None, 17, None, -15]], True),
 ('random9', [[-1, -16, 15, None, -9, 6, None, None, -6]], True),
 ('random10', [[0, -9, 16, -18, None, 5, None, None, -11, None, 11]], True)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
