"""Autotests for 047. Diameter of Binary Tree, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'diameterOfBinaryTree'
SPEC = {'args': {'0': 'tree'}}
CASES = [([[1, None, 2, 3, 4, 5]], 3), ([[1, 2, 3]], 2)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[1]], 0),
 ('two', [[1, 2]], 1),
 ('chain', [[1, 2, None, 3, None, 4, None, 5]], 4),
 ('not-through-root', [[1, 2, None, 3, 4, 5, None, None, 6, 7]], 5),
 ('full', [[1, 2, 3, 4, 5, 6, 7]], 4),
 ('random1', [[-2, None, 2]], 1),
 ('random2', [[5, -5, 1, None, 7, -7, -6, None, -3]], 5),
 ('random3', [[8, -1]], 1),
 ('random4', [[0, 2, -10, None, None, -9, 7, 10, None, None, 6, None, 0, -6, -9]], 6),
 ('random5', [[4, None, -10]], 1),
 ('random6',
  [[7,
    -10,
    None,
    -4,
    -1,
    -5,
    None,
    None,
    -7,
    None,
    -3,
    10,
    None,
    2,
    None,
    -2,
    None,
    None,
    3,
    10,
    -9,
    7]],
  11),
 ('random7', [[-10, 0, -4, None, None, -9, 1, -9, -8, -9, None, None, None, None, -10]], 5),
 ('random8',
  [[5,
    1,
    9,
    6,
    8,
    -2,
    8,
    -9,
    None,
    None,
    None,
    None,
    4,
    4,
    None,
    -10,
    None,
    None,
    None,
    6,
    None,
    -10,
    -1]],
  9),
 ('random9', [[4, 9, 1, None, None, -10, 8]], 3),
 ('random10',
  [[-6,
    -5,
    -7,
    -7,
    -3,
    -8,
    4,
    None,
    10,
    8,
    -10,
    None,
    -7,
    None,
    9,
    None,
    0,
    None,
    None,
    None,
    None,
    None,
    None,
    None,
    None,
    8]],
  8)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
