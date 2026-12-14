"""Autotests for 085. Pacific Atlantic Water Flow, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution.

Cells may be in any order.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'pacificAtlantic'
SPEC = {'mode': 'unordered'}
CASES = [([[[4, 2, 7, 3, 4], [7, 4, 6, 4, 7], [6, 3, 5, 3, 6]]],
  [[0, 2], [0, 4], [1, 0], [1, 1], [1, 2], [1, 3], [1, 4], [2, 0]]),
 ([[[1], [1]]], [[0, 0], [1, 0]])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[[5]]], [[0, 0]]),
 ('one-row', [[[1, 2, 3]]], [[0, 0], [0, 1], [0, 2]]),
 ('one-column', [[[3], [2], [1]]], [[0, 0], [1, 0], [2, 0]]),
 ('flat', [[[1, 1], [1, 1]]], [[0, 0], [0, 1], [1, 0], [1, 1]]),
 ('pit-in-middle',
  [[[3, 3, 3], [3, 1, 3], [3, 3, 3]]],
  [[0, 0], [0, 1], [0, 2], [1, 0], [1, 2], [2, 0], [2, 1], [2, 2]]),
 ('random1',
  [[[5, 3, 0, 0, 0], [0, 2, 2, 1, 0], [4, 1, 1, 4, 2], [4, 3, 0, 0, 5], [0, 2, 5, 4, 1]]],
  [[0, 0],
   [0, 1],
   [0, 2],
   [0, 3],
   [0, 4],
   [1, 1],
   [1, 2],
   [1, 3],
   [1, 4],
   [2, 0],
   [2, 3],
   [2, 4],
   [3, 0],
   [3, 1],
   [3, 4],
   [4, 0],
   [4, 1],
   [4, 2]]),
 ('random2',
  [[[3, 0], [3, 0], [2, 0], [5, 3]]],
  [[0, 0], [0, 1], [1, 0], [1, 1], [2, 0], [2, 1], [3, 0], [3, 1]]),
 ('random3', [[[0], [0], [1], [5], [1]]], [[0, 0], [1, 0], [2, 0], [3, 0], [4, 0]]),
 ('random4',
  [[[4, 5, 0], [2, 0, 0], [3, 1, 5]]],
  [[0, 0], [0, 1], [0, 2], [1, 0], [1, 1], [1, 2], [2, 0], [2, 1], [2, 2]]),
 ('random5',
  [[[2, 0, 2, 4], [1, 3, 1, 5], [0, 3, 0, 2]]],
  [[0, 0], [0, 2], [0, 3], [1, 0], [1, 1], [1, 3], [2, 0], [2, 1]]),
 ('random6', [[[4, 5], [4, 1]]], [[0, 0], [0, 1], [1, 0]]),
 ('random7',
  [[[3, 2, 3, 0], [2, 5, 4, 4]]],
  [[0, 0], [0, 2], [0, 3], [1, 0], [1, 1], [1, 2], [1, 3]]),
 ('random8', [[[4, 1], [2, 5], [3, 1], [0, 2]]], [[0, 0], [0, 1], [1, 1], [2, 0], [3, 0], [3, 1]]),
 ('random9', [[[0, 1]]], [[0, 0], [0, 1]]),
 ('random10',
  [[[1, 0, 2, 5, 0], [2, 3, 1, 0, 4], [5, 3, 2, 4, 3], [0, 1, 4, 5, 3]]],
  [[0, 3], [0, 4], [1, 1], [1, 4], [2, 0], [2, 1], [3, 0], [3, 1], [3, 2], [3, 3]])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
