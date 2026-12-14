"""Autotests for 137. Spiral Matrix, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'spiralOrder'
SPEC = {}
CASES = [([[[1, 2], [3, 4]]], [1, 2, 4, 3]),
 ([[[1, 2, 3], [4, 5, 6], [7, 8, 9]]], [1, 2, 3, 6, 9, 8, 7, 4, 5]),
 ([[[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]], [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[[7]]], [7]),
 ('one-row', [[[1, 2, 3]]], [1, 2, 3]),
 ('one-column', [[[1], [2], [3]]], [1, 2, 3]),
 ('two-columns', [[[1, 2], [3, 4], [5, 6]]], [1, 2, 4, 6, 5, 3]),
 ('wide', [[[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]]], [1, 2, 3, 4, 5, 10, 9, 8, 7, 6]),
 ('random1',
  [[[-3, -1, 5, -3, 3], [-9, 8, 9, -7, -8], [-2, 7, -5, 1, 9], [-4, -5, -7, 1, 4]]],
  [-3, -1, 5, -3, 3, -8, 9, 4, 1, -7, -5, -4, -2, -9, 8, 9, -7, 1, -5, 7]),
 ('random2', [[[6], [-3], [3]]], [6, -3, 3]),
 ('random3',
  [[[0, 2], [7, -9], [-7, -7], [5, -2], [-1, 6], [-9, -1]]],
  [0, 2, -9, -7, -2, 6, -1, -9, -1, 5, -7, 7]),
 ('random4', [[[-6, 3, 6, -2]]], [-6, 3, 6, -2]),
 ('random5',
  [[[7, 0, -6, -9, 1], [-7, 3, 3, 2, -4], [-1, -4, 7, -7, 4], [6, 7, -6, 7, -5]]],
  [7, 0, -6, -9, 1, -4, 4, -5, 7, -6, 7, 6, -1, -7, 3, 3, 2, -7, 7, -4]),
 ('random6',
  [[[-1, 6], [-5, 9], [8, -8], [-8, -7], [-4, -5]]],
  [-1, 6, 9, -8, -7, -5, -4, -8, 8, -5]),
 ('random7',
  [[[7, -1, -2, 0, -8, -7],
    [-1, 9, 5, 2, -1, -4],
    [1, -7, 3, 1, 1, 3],
    [6, -4, 8, -5, 9, 2],
    [6, 7, -4, 0, -4, 7],
    [-5, 2, 5, 1, -8, 2]]],
  [7,
   -1,
   -2,
   0,
   -8,
   -7,
   -4,
   3,
   2,
   7,
   2,
   -8,
   1,
   5,
   2,
   -5,
   6,
   6,
   1,
   -1,
   9,
   5,
   2,
   -1,
   1,
   9,
   -4,
   0,
   -4,
   7,
   -4,
   -7,
   3,
   1,
   -5,
   8]),
 ('random8',
  [[[-2, 5, -3], [7, -8, 4], [-6, 3, 0], [2, 4, 3], [1, -7, 7]]],
  [-2, 5, -3, 4, 0, 3, 7, -7, 1, 2, -6, 7, -8, 3, 4]),
 ('random9', [[[8], [5], [-9], [8], [-1], [-1]]], [8, 5, -9, 8, -1, -1]),
 ('random10', [[[-2, -1]]], [-2, -1])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
