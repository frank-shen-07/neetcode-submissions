"""Autotests for 044. Reverse Nodes in K-Group, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'reverseKGroup'
SPEC = {'args': {'0': 'linked'}, 'ret': 'linked'}
CASES = [([[1, 2, 3, 4, 5, 6], 3], [3, 2, 1, 6, 5, 4]), ([[1, 2, 3, 4, 5], 3], [3, 2, 1, 4, 5])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('k-one', [[1, 2, 3], 1], [1, 2, 3]),
 ('k-equals-n', [[1, 2, 3], 3], [3, 2, 1]),
 ('single', [[1], 1], [1]),
 ('leftover', [[1, 2, 3, 4, 5], 2], [2, 1, 4, 3, 5]),
 ('exact-multiple', [[1, 2, 3, 4], 2], [2, 1, 4, 3]),
 ('random1',
  [[7, 11, 14, 14, 19, 1, 6, 4, 4, 17, 6, 15, 16], 1],
  [7, 11, 14, 14, 19, 1, 6, 4, 4, 17, 6, 15, 16]),
 ('random2', [[10], 1], [10]),
 ('random3', [[5, 9, 13, 9, 4, 16, 9, 14, 6], 3], [13, 9, 5, 16, 4, 9, 6, 14, 9]),
 ('random4', [[7, 20, 19, 7], 3], [19, 20, 7, 7]),
 ('random5',
  [[20, 1, 8, 6, 7, 11, 7, 11, 20, 17, 16, 13, 19, 15], 1],
  [20, 1, 8, 6, 7, 11, 7, 11, 20, 17, 16, 13, 19, 15]),
 ('random6',
  [[13, 13, 19, 18, 7, 18, 8, 6, 6, 11, 5, 7], 10],
  [11, 6, 6, 8, 18, 7, 18, 19, 13, 13, 5, 7]),
 ('random7', [[16], 1], [16]),
 ('random8',
  [[1, 7, 8, 11, 17, 15, 10, 20, 16, 16, 17, 20, 2], 7],
  [10, 15, 17, 11, 8, 7, 1, 20, 16, 16, 17, 20, 2]),
 ('random9', [[1, 11, 3, 16, 9, 14, 14, 0, 16, 1, 4], 5], [9, 16, 3, 11, 1, 1, 16, 0, 14, 14, 4]),
 ('random10',
  [[6, 13, 11, 3, 0, 19, 5, 14, 20, 9, 12, 10], 5],
  [0, 3, 11, 13, 6, 9, 20, 14, 5, 19, 12, 10])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
