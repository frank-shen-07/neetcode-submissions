"""Autotests for 048. Balanced Binary Tree, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'isBalanced'
SPEC = {'args': {'0': 'tree'}}
CASES = [([[1, 2, 3, None, None, 4]], True), ([[1, 2, 3, None, None, 4, None, 5]], False), ([[]], True)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[1]], True),
 ('two', [[1, 2]], True),
 ('chain-3', [[1, 2, None, 3]], False),
 ('full', [[1, 2, 3, 4, 5, 6, 7]], True),
 ('unbalanced-deep', [[1, 2, 2, 3, 3, None, None, 4, 4]], False),
 ('balanced-not-full', [[1, 2, 3, 4, None, None, 5]], True),
 ('random1', [[-2, -9, -5, None, None, -4]], True),
 ('random2', [[-4, -1, -9, -10, -7, -7, None, 4]], True),
 ('random3',
  [[4,
    -10,
    3,
    None,
    4,
    4,
    -10,
    None,
    None,
    7,
    -1,
    None,
    4,
    -4,
    1,
    None,
    None,
    None,
    None,
    None,
    10]],
  False),
 ('random4', [[0, -9, 7, 7, 3, -7, 1, None, 9]], True),
 ('random5',
  [[3, 10, 2, -4, None, None, None, -10, -6, None, None, -10, -6, None, -6, None, -4]],
  False),
 ('random6', [[1, 6, 5, None, 6]], True),
 ('random7', [[-6, -6, None, 7, 5, -10, None, None, 6, None, None, -2, 2, 10, -4]], False),
 ('random8', [[]], True),
 ('random9', [[2, -4]], True),
 ('random10',
  [[-8, 4, -8, None, 9, -4, -7, None, 1, 9, None, None, None, None, -1, -7, None, -10]],
  False)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
