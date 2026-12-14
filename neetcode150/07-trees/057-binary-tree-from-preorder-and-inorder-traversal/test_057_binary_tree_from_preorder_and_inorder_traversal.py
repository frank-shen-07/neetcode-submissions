"""Autotests for 057. Construct Binary Tree from Preorder and Inorder Traversal, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'buildTree'
SPEC = {'ret': 'tree'}
CASES = [([[1, 2, 3, 4], [2, 1, 3, 4]], [1, 2, 3, None, None, None, 4]), ([[1], [1]], [1])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('left-chain', [[3, 2, 1], [1, 2, 3]], [3, 2, None, 1]),
 ('right-chain', [[1, 2, 3], [1, 2, 3]], [1, None, 2, None, 3]),
 ('negatives', [[-1, -2, -3], [-2, -1, -3]], [-1, -2, -3]),
 ('classic', [[3, 9, 20, 15, 7], [9, 3, 15, 20, 7]], [3, 9, 20, None, None, 15, 7]),
 ('random1',
  [[15, 2, 7, -10, 16, 6, -6, -20, -4], [2, 7, 15, 16, -10, 6, -20, -6, -4]],
  [15, 2, -10, None, 7, 16, 6, None, None, None, None, None, -6, -20, -4]),
 ('random2', [[20], [20]], [20]),
 ('random3', [[14], [14]], [14]),
 ('random4',
  [[12, -15, 19, -10, 15, -8, -19, -12, -11], [-10, 19, -15, 12, -19, -12, -8, 15, -11]],
  [12, -15, 15, 19, None, -8, -11, -10, None, -19, None, None, None, None, None, None, -12]),
 ('random5',
  [[14, -11, -12, -18, 15, -1, -13, -4], [14, -12, -18, -1, 15, -11, -4, -13]],
  [14, None, -11, -12, -13, None, -18, -4, None, None, 15, None, None, -1]),
 ('random6',
  [[1, -3, 3, -1, 0, 2, 9], [-3, -1, 3, 0, 1, 2, 9]],
  [1, -3, 2, None, 3, None, 9, -1, 0]),
 ('random7', [[-15, 4, 14], [-15, 4, 14]], [-15, None, 4, None, 14]),
 ('random8',
  [[-14, 13, 12, -8, 0, -15, 3, 18, -1, 11, 16, -16],
   [-8, 12, 0, 13, -15, -14, 3, -1, 16, 11, 18, -16]],
  [-14,
   13,
   3,
   12,
   -15,
   None,
   18,
   -8,
   0,
   None,
   None,
   -1,
   -16,
   None,
   None,
   None,
   None,
   None,
   11,
   None,
   None,
   16]),
 ('random9',
  [[15, 19, 10, 0, -8, 16, -2, 2], [19, 10, -8, 0, 15, -2, 2, 16]],
  [15, 19, 16, None, 10, -2, None, None, 0, None, 2, -8]),
 ('random10',
  [[-17, 20, -2, -4, -13, 18, 0, -14, 7], [-2, 20, -4, 18, -13, 0, -14, -17, 7]],
  [-17, 20, 7, -2, -4, None, None, None, None, None, -13, 18, 0, None, None, None, -14])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
