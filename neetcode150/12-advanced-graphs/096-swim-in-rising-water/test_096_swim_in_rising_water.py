"""Autotests for 096. Swim in Rising Water, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'swimInWater'
SPEC = {}
CASES = [([[[0, 1], [2, 3]]], 3), ([[[0, 1, 2, 10], [9, 14, 4, 13], [12, 3, 8, 15], [11, 5, 7, 6]]], 8)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[[0]]], 0),
 ('end-is-max', [[[0, 2], [1, 3]]], 3),
 ('start-high', [[[3, 2], [0, 1]]], 3),
 ('snake',
  [[[0, 1, 2, 3, 4],
    [24, 23, 22, 21, 5],
    [12, 13, 14, 15, 16],
    [11, 17, 18, 19, 20],
    [10, 9, 8, 7, 6]]],
  16),
 ('random1', [[[13, 12, 2, 5], [15, 11, 9, 14], [0, 10, 4, 1], [8, 7, 6, 3]]], 13),
 ('random2', [[[0]]], 0),
 ('random3', [[[13, 10, 14, 5], [15, 11, 2, 8], [0, 9, 12, 4], [1, 3, 7, 6]]], 13),
 ('random4',
  [[[2, 3, 18, 19, 12],
    [8, 13, 16, 0, 20],
    [10, 22, 21, 24, 1],
    [17, 4, 23, 11, 5],
    [9, 6, 14, 15, 7]]],
  17),
 ('random5', [[[2, 3], [0, 1]]], 2),
 ('random6', [[[2, 0, 3], [4, 7, 1], [5, 6, 8]]], 8),
 ('random7',
  [[[23, 4, 2, 14, 22],
    [18, 10, 3, 24, 9],
    [8, 1, 13, 19, 20],
    [6, 17, 15, 5, 16],
    [21, 12, 7, 0, 11]]],
  23),
 ('random8',
  [[[9, 16, 18, 19, 22],
    [14, 24, 4, 3, 7],
    [10, 5, 11, 1, 15],
    [6, 21, 13, 20, 17],
    [2, 0, 8, 12, 23]]],
  23),
 ('random9', [[[5, 6, 2], [1, 7, 3], [8, 0, 4]]], 6),
 ('random10',
  [[[7, 9, 14, 1, 24],
    [12, 4, 18, 11, 17],
    [19, 21, 20, 22, 10],
    [23, 8, 3, 13, 6],
    [2, 15, 5, 16, 0]]],
  17)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
