"""Autotests for 054. Count Good Nodes in Binary Tree, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'goodNodes'
SPEC = {'args': {'0': 'tree'}}
CASES = [([[2, 1, 1, 3, None, 1, 5]], 3), ([[1, 2, -1, 3, 4]], 4)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[5]], 1),
 ('all-equal', [[3, 3, 3, 3]], 4),
 ('decreasing-chain', [[5, 4, None, 3, None, 2]], 1),
 ('increasing-chain', [[1, 2, None, 3, None, 4]], 4),
 ('negatives', [[-1, -5, -2, -10, 0]], 2),
 ('classic', [[3, 1, 4, 3, None, 1, 5]], 4),
 ('random1', [[6, -10]], 1),
 ('random2', [[4, 9, -1, None, 8, -9, None, None, None, -4]], 2),
 ('random3',
  [[7, -2, 4, 5, None, -1, None, 0, 5, None, None, None, None, 4, 0, None, None, None, 5]],
  1),
 ('random4',
  [[8, -5, -4, 1, -7, 1, -7, None, None, 6, None, None, None, 0, None, None, None, None, -10, 3]],
  1),
 ('random5',
  [[-3, -6, None, 9, -2, -9, 2, None, 8, 9, None, -5, None, 9, None, None, None, -4, -2, -5]],
  6),
 ('random6',
  [[-5,
    5,
    -10,
    None,
    None,
    1,
    6,
    None,
    0,
    -5,
    1,
    None,
    None,
    5,
    None,
    -3,
    None,
    None,
    4,
    1,
    -2,
    None,
    None,
    None,
    1]],
  4),
 ('random7', [[-1, None, 7]], 2),
 ('random8', [[8, -7, -2, -6, 5, -8, None, None, None, None, 8]], 2),
 ('random9', [[-6, -5, 6, None, None, -3, -3]], 3),
 ('random10', [[3, -10, -10, None, None, -4]], 1)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
