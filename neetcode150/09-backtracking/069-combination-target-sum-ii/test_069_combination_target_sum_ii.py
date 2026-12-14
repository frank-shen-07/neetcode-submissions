"""Autotests for 069. Combination Sum II, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution.

Combinations may be in any order.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'combinationSum2'
SPEC = {'mode': 'unordered_deep'}
CASES = [([[9, 2, 2, 4, 6, 1, 5], 8], [[1, 2, 5], [2, 2, 4], [2, 6]]),
 ([[1, 2, 3, 4, 5], 7], [[1, 2, 4], [2, 5], [3, 4]])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('all-same', [[1, 1, 1, 1], 2], [[1, 1]]),
 ('no-way', [[2, 4], 5], []),
 ('single', [[3], 3], [[3]]),
 ('use-all', [[1, 2, 3], 6], [[1, 2, 3]]),
 ('classic', [[10, 1, 2, 7, 6, 1, 5], 8], [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]),
 ('random1', [[3, 8, 2, 2, 3, 8], 8], [[2, 3, 3], [8]]),
 ('random2', [[7, 3, 8, 1], 9], [[1, 8]]),
 ('random3', [[7, 1, 3, 7], 13], []),
 ('random4', [[3, 3, 8, 6, 1, 2, 2], 2], [[2]]),
 ('random5', [[4, 7, 6, 3, 2, 7], 9], [[2, 3, 4], [2, 7], [3, 6]]),
 ('random6', [[6, 5, 3, 5, 1], 1], [[1]]),
 ('random7',
  [[3, 1, 1, 6, 6, 5, 1, 8, 7], 14],
  [[1, 1, 1, 3, 8],
   [1, 1, 1, 5, 6],
   [1, 1, 5, 7],
   [1, 1, 6, 6],
   [1, 5, 8],
   [1, 6, 7],
   [3, 5, 6],
   [6, 8]]),
 ('random8', [[8, 3, 1, 2, 1, 4, 6, 3], 6], [[1, 1, 4], [1, 2, 3], [2, 4], [3, 3], [6]]),
 ('random9',
  [[5, 4, 7, 2, 2, 3, 5, 6, 5], 15],
  [[2, 2, 4, 7],
   [2, 2, 5, 6],
   [2, 3, 4, 6],
   [2, 3, 5, 5],
   [2, 6, 7],
   [3, 5, 7],
   [4, 5, 6],
   [5, 5, 5]]),
 ('random10', [[7], 10], [])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
