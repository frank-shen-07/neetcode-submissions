"""Autotests for 024. Daily Temperatures, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'dailyTemperatures'
SPEC = {}
CASES = [([[30, 38, 30, 36, 35, 40, 28]], [1, 4, 1, 2, 1, 0, 0]), ([[22, 21, 20]], [0, 0, 0])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[50]], [0]),
 ('increasing', [[30, 40, 50, 60]], [1, 1, 1, 0]),
 ('decreasing', [[60, 50, 40]], [0, 0, 0]),
 ('flat', [[40, 40, 40]], [0, 0, 0]),
 ('warm-at-end', [[30, 30, 30, 31]], [3, 2, 1, 0]),
 ('classic', [[73, 74, 75, 71, 69, 72, 76, 73]], [1, 1, 4, 2, 1, 1, 0, 0]),
 ('random1',
  [[30, 37, 36, 35, 38, 31, 37, 38, 35, 35, 36, 31, 32]],
  [1, 3, 2, 1, 0, 1, 1, 0, 2, 1, 0, 1, 0]),
 ('random2',
  [[36, 31, 36, 32, 36, 37, 37, 38, 35, 39, 39, 31, 30]],
  [5, 1, 3, 1, 1, 2, 1, 2, 1, 0, 0, 0, 0]),
 ('random3', [[40, 31]], [0, 0]),
 ('random4', [[35, 35]], [0, 0]),
 ('random5',
  [[30, 35, 34, 32, 32, 32, 36, 34, 32, 31, 33, 39, 31, 37]],
  [1, 5, 4, 3, 2, 1, 5, 4, 2, 1, 1, 0, 1, 0]),
 ('random6', [[38, 30, 36, 30, 30, 33, 32, 35, 35, 37, 39]], [10, 1, 7, 2, 1, 2, 1, 2, 1, 1, 0]),
 ('random7', [[38, 36, 30]], [0, 0, 0]),
 ('random8', [[36, 31]], [0, 0]),
 ('random9',
  [[39, 36, 32, 33, 30, 32, 39, 40, 35, 34, 36, 37]],
  [7, 5, 1, 3, 1, 1, 1, 0, 2, 1, 1, 0]),
 ('random10', [[31, 39, 35, 31, 34, 30, 31, 39, 32]], [1, 0, 5, 1, 3, 1, 1, 0, 0])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
