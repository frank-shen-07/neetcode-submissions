"""Autotests for 062. K Closest Points to Origin, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution.

Points may be in any order.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'kClosest'
SPEC = {'mode': 'unordered'}
CASES = [([[[0, 2], [2, 2]], 1], [[0, 2]]), ([[[0, 2], [2, 0], [2, 2]], 2], [[0, 2], [2, 0]])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('all', [[[1, 3], [-2, 2]], 2], [[-2, 2], [1, 3]]),
 ('single', [[[5, 5]], 1], [[5, 5]]),
 ('origin', [[[0, 0], [1, 1]], 1], [[0, 0]]),
 ('negatives', [[[-1, -1], [3, 3], [-5, 0]], 2], [[-1, -1], [3, 3]]),
 ('classic', [[[3, 3], [5, -1], [-2, 4]], 2], [[3, 3], [-2, 4]]),
 ('random1', [[[-3, 1], [6, -8]], 1], [[-3, 1]]),
 ('random2',
  [[[4, -8], [-9, 6], [-7, -8], [2, 1], [6, 1], [3, 7], [6, 0], [1, 3], [-7, -10]], 6],
  [[2, 1], [1, 3], [6, 0], [6, 1], [3, 7], [4, -8]]),
 ('random3', [[[-2, 1], [8, -5]], 2], [[-2, 1], [8, -5]]),
 ('random4',
  [[[10, -2], [4, -4], [-5, 5], [-9, -1], [5, -1]], 5],
  [[5, -1], [4, -4], [-5, 5], [-9, -1], [10, -2]]),
 ('random5', [[[6, -2], [9, -6]], 1], [[6, -2]]),
 ('random6', [[[-5, 3], [9, 5], [-2, 3]], 2], [[-2, 3], [-5, 3]]),
 ('random7',
  [[[-1, -10], [4, 8], [-4, 3], [2, -3], [5, -5], [-7, 6]], 5],
  [[2, -3], [-4, 3], [5, -5], [4, 8], [-7, 6]]),
 ('random8',
  [[[-4, 9], [5, 9], [6, 9], [-5, -4], [-5, -2], [-6, 2], [-5, 5]], 7],
  [[-5, -2], [-6, 2], [-5, -4], [-5, 5], [-4, 9], [5, 9], [6, 9]]),
 ('random9',
  [[[2, 7], [5, -1], [-7, -8], [4, 8], [-9, -7], [-2, -4], [0, 3], [-5, -3], [1, 8], [1, 0]], 2],
  [[1, 0], [0, 3]]),
 ('random10', [[[-6, 6], [8, 9]], 2], [[-6, 6], [8, 9]])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
