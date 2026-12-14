"""Autotests for 053. Binary Tree Right Side View, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'rightSideView'
SPEC = {'args': {'0': 'tree'}}
CASES = [([[1, 2, 3, None, 4, None, 5]], [1, 3, 5]),
 ([[1, 2, 3, 4, None, None, None, 5]], [1, 3, 4, 5]),
 ([[1, None, 2]], [1, 2]),
 ([[]], [])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[1]], [1]),
 ('left-chain', [[1, 2, None, 3, None, 4]], [1, 2, 3, 4]),
 ('left-deeper', [[1, 2, 3, 4]], [1, 3, 4]),
 ('right-chain', [[1, None, 2, None, 3]], [1, 2, 3]),
 ('random1',
  [[1,
    1,
    None,
    -8,
    10,
    None,
    None,
    3,
    -3,
    None,
    0,
    1,
    6,
    None,
    None,
    8,
    None,
    None,
    None,
    None,
    -6]],
  [1, 1, 10, -3, 6, 8, -6]),
 ('random2',
  [[-2, 2, 6, 6, None, None, -9, None, None, 1, 9, None, None, None, 8]],
  [-2, 6, -9, 9, 8]),
 ('random3', [[5]], [5]),
 ('random4',
  [[-4,
    -3,
    -1,
    3,
    1,
    7,
    None,
    5,
    None,
    1,
    None,
    9,
    6,
    None,
    None,
    None,
    None,
    -1,
    -1,
    None,
    None,
    None,
    5]],
  [-4, -1, 7, 6, -1, 5]),
 ('random5', [[-10]], [-10]),
 ('random6', [[7, 1, -10, -8, None, None, 10, 7, 1, 7, 9]], [7, -10, 10, 9]),
 ('random7', [[7, -8, 0, -8]], [7, 0, -8]),
 ('random8', [[-10, 2, 10, None, 2, -10, None, 0, None, None, 10]], [-10, 10, -10, 10]),
 ('random9',
  [[4, 5, 3, -4, -1, -8, None, None, None, None, -8, -8, -10, 5, None, None, None, None, -3]],
  [4, 3, -8, -10, -3]),
 ('random10', [[7, -9, -4, None, 8, None, -3, None, None, -9, -9, None, 3]], [7, -4, -3, -9, 3])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
