"""Autotests for 052. Binary Tree Level Order Traversal, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'levelOrder'
SPEC = {'args': {'0': 'tree'}}
CASES = [([[1, 2, 3, 4, 5, 6, 7]], [[1], [2, 3], [4, 5, 6, 7]]), ([[1]], [[1]]), ([[]], [])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('left-chain', [[1, 2, None, 3, None, 4]], [[1], [2], [3], [4]]),
 ('right-chain', [[1, None, 2, None, 3, None, 4]], [[1], [2], [3], [4]]),
 ('negatives', [[-1, -2, -3]], [[-1], [-2, -3]]),
 ('sparse', [[3, 9, 20, None, None, 15, 7]], [[3], [9, 20], [15, 7]]),
 ('random1', [[10, None, -7, -6, 0]], [[10], [-7], [-6, 0]]),
 ('random2', [[3, None, 8]], [[3], [8]]),
 ('random3', [[]], []),
 ('random4',
  [[-3,
    2,
    -1,
    -4,
    -7,
    -5,
    None,
    10,
    6,
    -1,
    None,
    None,
    1,
    None,
    None,
    -7,
    3,
    None,
    3,
    4,
    None,
    None,
    None,
    None,
    None,
    None,
    -8]],
  [[-3], [2, -1], [-4, -7, -5], [10, 6, -1, 1], [-7, 3, 3, 4], [-8]]),
 ('random5',
  [[1, -9, None, -10, -7, None, None, 3, -6, -5, None, 2, -1]],
  [[1], [-9], [-10, -7], [3, -6], [-5, 2, -1]]),
 ('random6',
  [[8, -5, None, 8, -9, None, 1, -2, 6, -1, None, None, 8, None, None, 9, None, None, 6]],
  [[8], [-5], [8, -9], [1, -2, 6], [-1, 8], [9, 6]]),
 ('random7', [[2, -4, -9, -4, None, None, 0]], [[2], [-4, -9], [-4, 0]]),
 ('random8',
  [[-6, 8, -3, None, None, None, -8, None, 10, None, 3, None, -2]],
  [[-6], [8, -3], [-8], [10], [3], [-2]]),
 ('random9',
  [[-3, -1, -10, -9, None, None, 5, None, None, 4, -1, 3, 4, None, 5]],
  [[-3], [-1, -10], [-9, 5], [4, -1], [3, 4, 5]]),
 ('random10',
  [[-2, 7, 3, -8, None, None, None, -9, None, -1, 2, -2, None, -1, -2, None, 9, None, 7]],
  [[-2], [7, 3], [-8], [-9], [-1, 2], [-2, -1, -2], [9, 7]])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
