"""Autotests for 012. 3Sum, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution.

Triplets may be in any order.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'threeSum'
SPEC = {'mode': 'unordered_deep'}
CASES = [([[-1, 0, 1, 2, -1, -4]], [[-1, -1, 2], [-1, 0, 1]]),
 ([[0, 1, 1]], []),
 ([[0, 0, 0]], [[0, 0, 0]])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('three-zeros', [[0, 0, 0]], [[0, 0, 0]]),
 ('many-zeros', [[0, 0, 0, 0, 0]], [[0, 0, 0]]),
 ('no-answer', [[1, 2, 3]], []),
 ('duplicates', [[-2, 0, 0, 2, 2]], [[-2, 0, 2]]),
 ('all-negative', [[-1, -2, -3]], []),
 ('two-pairs', [[-4, -1, -1, 0, 1, 2]], [[-1, -1, 2], [-1, 0, 1]]),
 ('repeated-triplet', [[-1, -1, 2, -1, 2]], [[-1, -1, 2]]),
 ('big-values', [[100000, -100000, 0, 50000, -50000]], [[-100000, 0, 100000], [-50000, 0, 50000]]),
 ('random1', [[-4, -4, 0, -3, 3, -6, -1, -2]], [[-3, 0, 3], [-2, -1, 3]]),
 ('random2',
  [[2, 3, -3, 4, -4, 1, 0, -6, 0]],
  [[-6, 2, 4], [-4, 0, 4], [-4, 1, 3], [-3, 0, 3], [-3, 1, 2]]),
 ('random3',
  [[-5, 1, 3, -3, 0, 1, 5, -1, -4, -3]],
  [[-5, 0, 5], [-4, -1, 5], [-4, 1, 3], [-3, 0, 3], [-1, 0, 1]]),
 ('random4',
  [[0, 2, -4, 1, 4, 2, -2, -3, -5, 5, -4, -6]],
  [[-6, 1, 5],
   [-6, 2, 4],
   [-5, 0, 5],
   [-5, 1, 4],
   [-4, 0, 4],
   [-4, 2, 2],
   [-3, -2, 5],
   [-3, 1, 2],
   [-2, 0, 2]]),
 ('random5', [[5, -5, 2, -6, -3, 6, 2]], []),
 ('random6', [[-1, 6, -3, -3, 6]], [[-3, -3, 6]]),
 ('random7', [[6, -4, 6]], []),
 ('random8', [[3, -3, 2, 2, 2, 4, -1, 2, 2, 2, 0]], [[-3, -1, 4], [-3, 0, 3]]),
 ('random9', [[-1, 6, 4, 3]], []),
 ('random10', [[-4, -1, 6, -6, 5, -4, -6, -3, 5, -3, -4]], [[-4, -1, 5], [-3, -3, 6]])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
