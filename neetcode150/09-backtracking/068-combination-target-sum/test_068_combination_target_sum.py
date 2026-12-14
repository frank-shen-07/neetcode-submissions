"""Autotests for 068. Combination Sum, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution.

Combinations may be in any order.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'combinationSum'
SPEC = {'mode': 'unordered_deep'}
CASES = [([[2, 5, 6, 9], 9], [[2, 2, 5], [9]]),
 ([[3, 4, 5], 16], [[3, 3, 3, 3, 4], [3, 3, 5, 5], [4, 4, 4, 4], [3, 4, 4, 5]]),
 ([[3], 5], [])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single-exact', [[7], 7], [[7]]),
 ('no-way', [[5, 10], 3], []),
 ('only-ones', [[1], 4], [[1, 1, 1, 1]]),
 ('target-smaller-than-all', [[3, 4], 2], []),
 ('classic', [[2, 3, 6, 7], 7], [[2, 2, 3], [7]]),
 ('random1', [[9, 5, 8, 6], 12], [[6, 6]]),
 ('random2',
  [[10, 2, 5, 4], 14],
  [[2, 2, 2, 2, 2, 2, 2],
   [2, 2, 2, 2, 2, 4],
   [2, 2, 2, 4, 4],
   [2, 2, 5, 5],
   [2, 2, 10],
   [2, 4, 4, 4],
   [4, 5, 5],
   [4, 10]]),
 ('random3',
  [[3, 7, 2], 18],
  [[2, 2, 2, 2, 2, 2, 2, 2, 2],
   [2, 2, 2, 2, 2, 2, 3, 3],
   [2, 2, 2, 2, 3, 7],
   [2, 2, 2, 3, 3, 3, 3],
   [2, 2, 7, 7],
   [2, 3, 3, 3, 7],
   [3, 3, 3, 3, 3, 3]]),
 ('random4', [[6, 3], 2], []),
 ('random5', [[10, 5, 9], 19], [[5, 5, 9], [9, 10]]),
 ('random6', [[11, 3, 9, 5], 8], [[3, 5]]),
 ('random7', [[8], 9], []),
 ('random8', [[11, 9, 5], 13], []),
 ('random9', [[8, 10, 6], 17], []),
 ('random10',
  [[2, 7, 3], 17],
  [[2, 2, 2, 2, 2, 2, 2, 3],
   [2, 2, 2, 2, 2, 7],
   [2, 2, 2, 2, 3, 3, 3],
   [2, 2, 3, 3, 7],
   [2, 3, 3, 3, 3, 3],
   [3, 7, 7]])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
