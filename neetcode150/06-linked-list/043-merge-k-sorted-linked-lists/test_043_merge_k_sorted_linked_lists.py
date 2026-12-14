"""Autotests for 043. Merge K Sorted Linked Lists, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'mergeKLists'
SPEC = {'args': {'0': 'linked_many'}, 'ret': 'linked'}
CASES = [([[[1, 2, 4], [1, 3, 5], [3, 6]]], [1, 1, 2, 3, 3, 4, 5, 6]), ([[]], []), ([[[]]], [])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('one-list', [[[1, 2, 3]]], [1, 2, 3]),
 ('several-empty', [[[], [], []]], []),
 ('some-empty', [[[], [1], [], [0]]], [0, 1]),
 ('equal-values', [[[1, 1], [1, 1], [1]]], [1, 1, 1, 1, 1]),
 ('negatives', [[[-3, -1], [-2, 4], [0]]], [-3, -2, -1, 0, 4]),
 ('random1', [[[0, 5], [-3], [], [-5, -2]]], [-5, -3, -2, 0, 5]),
 ('random2',
  [[[-8, -3, -2, -1, 4], [0, 3, 10], [10], [-1, -1, 9, 10], [-9], [-9, 8]]],
  [-9, -9, -8, -3, -2, -1, -1, -1, 0, 3, 4, 8, 9, 10, 10, 10]),
 ('random3', [[]], []),
 ('random4',
  [[[-9, -8, -4, 0, 10], [-8, -7, -2, 8, 8], [-4, -2, -2, 9], [-7, 1], [-8]]],
  [-9, -8, -8, -8, -7, -7, -4, -4, -2, -2, -2, 0, 1, 8, 8, 9, 10]),
 ('random5',
  [[[-4, -3, 7, 7], [-9, 2, 7, 9], [-7, -1], [-2, 3], [5, 9], [-6, -3, -2, 1, 9]]],
  [-9, -7, -6, -4, -3, -3, -2, -2, -1, 1, 2, 3, 5, 7, 7, 7, 9, 9, 9]),
 ('random6', [[[2, 4], [-2, 6, 7], []]], [-2, 2, 4, 6, 7]),
 ('random7',
  [[[0, 7, 9], [], [-3, -3, 0, 4, 10], [-10, -7, -2, 8], [1, 10], []]],
  [-10, -7, -3, -3, -2, 0, 0, 1, 4, 7, 8, 9, 10, 10]),
 ('random8', [[[-9, -5, 2, 8, 9], [], [1, 2, 10, 10]]], [-9, -5, 1, 2, 2, 8, 9, 10, 10]),
 ('random9', [[[5], [-6, -2, 5, 10]]], [-6, -2, 5, 5, 10]),
 ('random10',
  [[[-9, -1, 9], [-7, 1, 8], [-7, -4, 6], [-4, -2], [-10, -5, 4, 5], [-10]]],
  [-10, -10, -9, -7, -7, -5, -4, -4, -2, -1, 1, 4, 5, 6, 8, 9])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
