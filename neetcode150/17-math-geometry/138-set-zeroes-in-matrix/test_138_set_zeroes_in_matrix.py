"""Autotests for 138. Set Matrix Zeroes, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution.

The matrix is checked after your method changes it in place.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'setZeroes'
SPEC = {'inplace': 0}
CASES = [([[[0, 1], [1, 0]]], [[0, 0], [0, 0]]),
 ([[[1, 2, 3], [4, 0, 5], [6, 7, 8]]], [[1, 0, 3], [0, 0, 0], [6, 0, 8]])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single-zero', [[[0]]], [[0]]),
 ('single-one', [[[1]]], [[1]]),
 ('no-zeros', [[[1, 2], [3, 4]]], [[1, 2], [3, 4]]),
 ('corner-zero', [[[0, 1, 2], [3, 4, 5]]], [[0, 0, 0], [0, 4, 5]]),
 ('first-row-zero', [[[1, 0, 1], [1, 1, 1], [1, 1, 1]]], [[0, 0, 0], [1, 0, 1], [1, 0, 1]]),
 ('all-zero', [[[0, 0], [0, 0]]], [[0, 0], [0, 0]]),
 ('random1',
  [[[4, 2, 3, 1, 3], [5, 3, 3, 1, 2], [3, 6, 2, 2, 6]]],
  [[4, 2, 3, 1, 3], [5, 3, 3, 1, 2], [3, 6, 2, 2, 6]]),
 ('random2', [[[3, 4]]], [[3, 4]]),
 ('random3', [[[0, 5, 5, 0, 1]]], [[0, 0, 0, 0, 0]]),
 ('random4', [[[5, 3, 4, 4], [0, 2, 1, 4]]], [[0, 3, 4, 4], [0, 0, 0, 0]]),
 ('random5',
  [[[0, 2, 1, 6], [6, 4, 1, 4], [4, 0, 6, 3], [1, 4, 2, 6], [2, 6, 1, 0], [5, 2, 5, 2]]],
  [[0, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0], [0, 0, 2, 0], [0, 0, 0, 0], [0, 0, 5, 0]]),
 ('random6',
  [[[2, 1, 2], [3, 0, 3], [0, 6, 1], [3, 1, 3], [0, 2, 5]]],
  [[0, 0, 2], [0, 0, 0], [0, 0, 0], [0, 0, 3], [0, 0, 0]]),
 ('random7',
  [[[0, 3, 1, 4], [4, 2, 1, 0], [0, 0, 5, 1], [0, 0, 6, 5]]],
  [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]),
 ('random8',
  [[[3, 5, 1, 4, 3, 5], [5, 4, 2, 2, 3, 5], [3, 0, 6, 5, 1, 2]]],
  [[3, 0, 1, 4, 3, 5], [5, 0, 2, 2, 3, 5], [0, 0, 0, 0, 0, 0]]),
 ('random9',
  [[[5, 0, 4, 3], [4, 0, 5, 5], [0, 6, 5, 4], [1, 1, 2, 4]]],
  [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 2, 4]]),
 ('random10',
  [[[4, 1, 5, 5], [0, 1, 0, 6], [2, 4, 0, 3], [4, 4, 4, 4], [2, 5, 2, 4]]],
  [[0, 1, 0, 5], [0, 0, 0, 0], [0, 0, 0, 0], [0, 4, 0, 4], [0, 5, 0, 4]])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
