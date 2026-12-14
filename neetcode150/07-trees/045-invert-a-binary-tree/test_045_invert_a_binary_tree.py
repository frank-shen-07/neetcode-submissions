"""Autotests for 045. Invert Binary Tree, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'invertTree'
SPEC = {'args': {'0': 'tree'}, 'ret': 'tree'}
CASES = [([[1, 2, 3, 4, 5, 6, 7]], [1, 3, 2, 7, 6, 5, 4]), ([[3, 2, 1]], [3, 1, 2]), ([[]], [])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[1]], [1]),
 ('left-only', [[1, 2]], [1, None, 2]),
 ('right-only', [[1, None, 2]], [1, 2]),
 ('left-chain', [[1, 2, None, 3, None, 4]], [1, None, 2, None, 3, None, 4]),
 ('negatives', [[-1, -2, -3, None, -4]], [-1, -3, -2, None, None, -4]),
 ('random1',
  [[-9, 3, 4, -7, 0, 5, None, -6, None, None, 5, 5, 4]],
  [-9, 4, 3, None, 5, 0, -7, 4, 5, 5, None, None, -6]),
 ('random2',
  [[-4, -2, None, 0, 2, None, -8, 10, -10, 4, None, 4, None, -1, 0, None, None, -10]],
  [-4,
   None,
   -2,
   2,
   0,
   -10,
   10,
   -8,
   None,
   0,
   -1,
   None,
   4,
   None,
   4,
   None,
   None,
   None,
   None,
   None,
   -10]),
 ('random3',
  [[7, -8, 6, 7, 1, 3, None, None, None, None, 9, -2, -3, -8, None, None, None, None, -4]],
  [7, 6, -8, None, 3, 1, 7, -3, -2, 9, None, None, None, -4, None, None, None, None, -8]),
 ('random4',
  [[-5, -5, -9, 0, 5, 9, 9, None, None, 9, None, None, 4, None, None, None, None, -10, -5]],
  [-5, -9, -5, 9, 9, 5, 0, None, None, 4, None, None, 9, None, None, -5, -10]),
 ('random5', [[-5, -8, None, 8, -3, None, None, None, -6]], [-5, None, -8, -3, 8, -6]),
 ('random6',
  [[1,
    8,
    -8,
    7,
    -1,
    -4,
    9,
    None,
    -1,
    None,
    -3,
    None,
    None,
    None,
    None,
    None,
    None,
    -6,
    9,
    None,
    None,
    None,
    5]],
  [1, -8, 8, 9, -4, -1, 7, None, None, None, None, -3, None, -1, None, 9, -6, None, None, 5]),
 ('random7',
  [[6, None, -1, 9, -7, 8, 6, None, -8, 6, -1, None, 5]],
  [6, -1, None, -7, 9, -8, None, 6, 8, None, None, 5, None, -1, 6]),
 ('random8', [[3]], [3]),
 ('random9',
  [[6, 10, 6, -8, -4, None, None, None, None, None, -9]],
  [6, 6, 10, None, None, -4, -8, -9]),
 ('random10',
  [[-3, 1, -8, None, 3, None, None, 0, None, 2, -7, None, 6, 7, None, None, None, None, -7]],
  [-3, -8, 1, None, None, 3, None, None, 0, -7, 2, None, 7, 6, None, -7])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
