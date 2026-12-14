"""Autotests for 136. Rotate Image, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution.

The matrix is checked after your method changes it in place.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'rotate'
SPEC = {'inplace': 0}
CASES = [([[[1, 2], [3, 4]]], [[3, 1], [4, 2]]),
 ([[[1, 2, 3], [4, 5, 6], [7, 8, 9]]], [[7, 4, 1], [8, 5, 2], [9, 6, 3]])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('one-by-one', [[[5]]], [[5]]),
 ('four',
  [[[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]],
  [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]]),
 ('negatives', [[[-1, -2], [-3, -4]]], [[-3, -1], [-4, -2]]),
 ('random1', [[[-8]]], [[-8]]),
 ('random2', [[[2, 1, 1], [1, -6, 8], [-6, -4, 6]]], [[-6, 1, 2], [-4, -6, 1], [6, 8, 1]]),
 ('random3',
  [[[-8, 2, -7, -1, 1],
    [7, 4, 0, -2, 0],
    [8, -1, 3, 1, -6],
    [-9, -3, -8, 2, 7],
    [-6, -3, -6, 2, 8]]],
  [[-6, -9, 8, 7, -8],
   [-3, -3, -1, 4, 2],
   [-6, -8, 3, 0, -7],
   [2, 2, 1, -2, -1],
   [8, 7, -6, 0, 1]]),
 ('random4', [[[-7, 5, 1], [4, -8, -2], [-6, 4, -9]]], [[-6, 4, -7], [4, -8, 5], [-9, -2, 1]]),
 ('random5',
  [[[-1, 6, -3, -6, 5, -5],
    [-7, 3, -9, 8, -4, -8],
    [-6, -7, 5, -8, 8, -1],
    [-7, 4, -3, 2, 6, -8],
    [9, 1, 8, -2, 0, 3],
    [4, 9, 0, -3, -2, 6]]],
  [[4, 9, -7, -6, -7, -1],
   [9, 1, 4, -7, 3, 6],
   [0, 8, -3, 5, -9, -3],
   [-3, -2, 2, -8, 8, -6],
   [-2, 0, 6, 8, -4, 5],
   [6, 3, -8, -1, -8, -5]]),
 ('random6', [[[0, -7, -5], [-2, 2, -1], [-2, -8, -7]]], [[-2, -2, 0], [-8, 2, -7], [-7, -1, -5]]),
 ('random7',
  [[[-2, -1, -9, -3, -1],
    [-8, 4, 3, -2, -7],
    [-8, 1, 2, 3, 3],
    [3, 7, 6, -5, 6],
    [7, -6, 3, 9, 4]]],
  [[7, 3, -8, -8, -2], [-6, 7, 1, 4, -1], [3, 6, 2, 3, -9], [9, -5, 3, -2, -3], [4, 6, 3, -7, -1]]),
 ('random8',
  [[[5, 2, 6, -8, -2, 8],
    [3, 1, -4, 5, -4, -8],
    [2, -7, 0, 1, 1, 7],
    [0, 0, -6, -8, 9, 5],
    [1, -3, -7, 7, 9, -4],
    [-5, 2, 8, -9, -9, 0]]],
  [[-5, 1, 0, 2, 3, 5],
   [2, -3, 0, -7, 1, 2],
   [8, -7, -6, 0, -4, 6],
   [-9, 7, -8, 1, 5, -8],
   [-9, 9, 9, 1, -4, -2],
   [0, -4, 5, 7, -8, 8]]),
 ('random9',
  [[[1, 8, 1, 6], [2, -2, 0, -2], [6, -1, 5, 7], [6, -9, -2, 7]]],
  [[6, 6, 2, 1], [-9, -1, -2, 8], [-2, 5, 0, 1], [7, 7, -2, 6]]),
 ('random10', [[[8, 0], [-8, 2]]], [[-8, 8], [2, 0]])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
