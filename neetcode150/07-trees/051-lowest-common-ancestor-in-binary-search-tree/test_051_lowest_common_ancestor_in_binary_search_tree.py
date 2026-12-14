"""Autotests for 051. Lowest Common Ancestor in Binary Search Tree, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'lowestCommonAncestor'
SPEC = {'special': 'lca'}
CASES = [([[5, 3, 8, 1, 4, 7, 9, None, 2], 3, 8], 5), ([[5, 3, 8, 1, 4, 7, 9, None, 2], 3, 4], 3)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('root-and-child', [[2, 1], 2, 1], 2),
 ('child-and-root', [[2, 1, 3], 3, 2], 2),
 ('both-left', [[6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 3, 5], 4),
 ('split-at-root', [[6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 0, 9], 6),
 ('ancestor-is-p', [[6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 5], 2),
 ('chain', [[5, 4, None, 3, None, 2, None, 1], 1, 3], 3),
 ('random1', [[-13, None, -3], -3, -13], -13),
 ('random2', [[8, -20, 20, None, -15, None, None, None, -7, -9], -15, -9], -15),
 ('random3', [[19, -8, None, -11, 10, None, None, 6, 12, -3, None, None, 13], -8, 10], -8),
 ('random4', [[14, 9, None, -6, None, -17], -6, 9], 9),
 ('random5', [[-12, -19, 14, None, None, 8, None, None, 13], 14, 8], 14),
 ('random6', [[-9, -20, 5, None, None, None, 17, 6, 20], -20, 20], -9),
 ('random7',
  [[16, -19, 19, None, 14, 17, None, 6, None, None, None, 2, 10, -17, None, None, None, None, -16],
   19,
   16],
  16),
 ('random8',
  [[-9,
    -14,
    4,
    -17,
    -10,
    -6,
    18,
    None,
    -15,
    None,
    None,
    -7,
    -2,
    10,
    None,
    None,
    None,
    None,
    None,
    -5,
    0],
   -5,
   -17],
  -9),
 ('random9', [[-8, -13, 6, -15, None, -2, 12, None, None, -4, None, None, None, -5], -5, 12], 6),
 ('random10',
  [[20,
    -8,
    None,
    -18,
    17,
    None,
    -9,
    6,
    18,
    -10,
    None,
    None,
    10,
    None,
    None,
    -15,
    None,
    None,
    None,
    -17],
   20,
   -10],
  20)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
