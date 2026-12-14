"""Autotests for 037. Reorder Linked List, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution.

The list is checked after your method changes it in place.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'reorderList'
SPEC = {'args': {'0': 'linked'}, 'inplace': 0}
CASES = [([[2, 4, 6, 8]], [2, 8, 4, 6]), ([[2, 4, 6, 8, 10]], [2, 10, 4, 8, 6])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[1]], [1]),
 ('two', [[1, 2]], [1, 2]),
 ('three', [[1, 2, 3]], [1, 3, 2]),
 ('duplicates', [[5, 5, 5, 5]], [5, 5, 5, 5]),
 ('random1', [[4, 5]], [4, 5]),
 ('random2',
  [[-7, -9, -10, 1, -1, 8, -3, 10, -6, 9, -10]],
  [-7, -10, -9, 9, -10, -6, 1, 10, -1, -3, 8]),
 ('random3', [[-6, -1, -9, 7, -8, 0, 2, -9, -2]], [-6, -2, -1, -9, -9, 2, 7, 0, -8]),
 ('random4', [[-10, 2, 3, 10, -3]], [-10, -3, 2, 10, 3]),
 ('random5', [[2, 1, -5]], [2, -5, 1]),
 ('random6', [[0, -5, -3, 9, 3, 3, 5, 4, 4]], [0, 4, -5, 4, -3, 5, 9, 3, 3]),
 ('random7', [[-7, -1, 0]], [-7, 0, -1]),
 ('random8',
  [[4, 1, 9, 2, -8, 9, -3, -5, 9, -3, 8, 4, -4]],
  [4, -4, 1, 4, 9, 8, 2, -3, -8, 9, 9, -5, -3]),
 ('random9',
  [[5, 1, 9, 0, -1, 6, -8, -10, 10, 3, -2, -10, 5, -8]],
  [5, -8, 1, 5, 9, -10, 0, -2, -1, 3, 6, 10, -8, -10]),
 ('random10',
  [[5, -10, 10, 5, 0, 0, -10, -2, 3, -8, 9, 5, 8, -3, 10]],
  [5, 10, -10, -3, 10, 8, 5, 5, 0, 9, 0, -8, -10, 3, -2])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
