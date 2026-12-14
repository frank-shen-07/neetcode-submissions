"""Autotests for 086. Surrounded Regions, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution.

The board is checked after your method changes it in place.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'solve'
SPEC = {'inplace': 0}
CASES = [([[['X', 'X', 'X', 'X'], ['X', 'O', 'O', 'X'], ['X', 'X', 'O', 'X'], ['X', 'O', 'X', 'X']]],
  [['X', 'X', 'X', 'X'], ['X', 'X', 'X', 'X'], ['X', 'X', 'X', 'X'], ['X', 'O', 'X', 'X']]),
 ([[['X']]], [['X']])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single-o', [[['O']]], [['O']]),
 ('all-o', [[['O', 'O'], ['O', 'O']]], [['O', 'O'], ['O', 'O']]),
 ('all-x', [[['X', 'X'], ['X', 'X']]], [['X', 'X'], ['X', 'X']]),
 ('one-row', [[['X', 'O', 'X']]], [['X', 'O', 'X']]),
 ('captured-center',
  [[['X', 'X', 'X'], ['X', 'O', 'X'], ['X', 'X', 'X']]],
  [['X', 'X', 'X'], ['X', 'X', 'X'], ['X', 'X', 'X']]),
 ('escapes-through-path',
  [[['X', 'X', 'X', 'X'], ['X', 'O', 'O', 'O'], ['X', 'X', 'X', 'X']]],
  [['X', 'X', 'X', 'X'], ['X', 'O', 'O', 'O'], ['X', 'X', 'X', 'X']]),
 ('random1',
  [[['X', 'O', 'X', 'X', 'X', 'O'],
    ['X', 'O', 'X', 'O', 'O', 'X'],
    ['X', 'X', 'X', 'O', 'X', 'X'],
    ['X', 'X', 'O', 'X', 'X', 'X'],
    ['X', 'O', 'O', 'O', 'X', 'O']]],
  [['X', 'O', 'X', 'X', 'X', 'O'],
   ['X', 'O', 'X', 'X', 'X', 'X'],
   ['X', 'X', 'X', 'X', 'X', 'X'],
   ['X', 'X', 'O', 'X', 'X', 'X'],
   ['X', 'O', 'O', 'O', 'X', 'O']]),
 ('random2',
  [[['X', 'X', 'X', 'X'], ['O', 'X', 'X', 'O'], ['X', 'O', 'X', 'X'], ['X', 'O', 'O', 'X']]],
  [['X', 'X', 'X', 'X'], ['O', 'X', 'X', 'O'], ['X', 'O', 'X', 'X'], ['X', 'O', 'O', 'X']]),
 ('random3', [[['O', 'X', 'X', 'X']]], [['O', 'X', 'X', 'X']]),
 ('random4',
  [[['X', 'O', 'O', 'X'], ['O', 'X', 'X', 'O']]],
  [['X', 'O', 'O', 'X'], ['O', 'X', 'X', 'O']]),
 ('random5', [[['X', 'X', 'X', 'O', 'X', 'X']]], [['X', 'X', 'X', 'O', 'X', 'X']]),
 ('random6',
  [[['X', 'X', 'X'],
    ['X', 'O', 'X'],
    ['X', 'X', 'O'],
    ['X', 'X', 'X'],
    ['X', 'X', 'O'],
    ['X', 'O', 'O']]],
  [['X', 'X', 'X'],
   ['X', 'X', 'X'],
   ['X', 'X', 'O'],
   ['X', 'X', 'X'],
   ['X', 'X', 'O'],
   ['X', 'O', 'O']]),
 ('random7', [[['X', 'O', 'X', 'X', 'O', 'O']]], [['X', 'O', 'X', 'X', 'O', 'O']]),
 ('random8',
  [[['O', 'X', 'O', 'X', 'O', 'X'],
    ['X', 'O', 'O', 'X', 'X', 'X'],
    ['O', 'X', 'X', 'X', 'O', 'X'],
    ['X', 'X', 'O', 'X', 'X', 'X']]],
  [['O', 'X', 'O', 'X', 'O', 'X'],
   ['X', 'O', 'O', 'X', 'X', 'X'],
   ['O', 'X', 'X', 'X', 'X', 'X'],
   ['X', 'X', 'O', 'X', 'X', 'X']]),
 ('random9',
  [[['X', 'X', 'X', 'X'], ['X', 'X', 'X', 'X'], ['X', 'X', 'X', 'X']]],
  [['X', 'X', 'X', 'X'], ['X', 'X', 'X', 'X'], ['X', 'X', 'X', 'X']]),
 ('random10',
  [[['O', 'X', 'O', 'O', 'X', 'X'],
    ['X', 'X', 'X', 'O', 'X', 'X'],
    ['O', 'O', 'X', 'X', 'X', 'X']]],
  [['O', 'X', 'O', 'O', 'X', 'X'], ['X', 'X', 'X', 'O', 'X', 'X'], ['O', 'O', 'X', 'X', 'X', 'X']])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
