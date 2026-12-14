"""Autotests for 039. Copy Linked List with Random Pointer, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution.

Checks the copy's values and random links, and that no original node is reused.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'copyRandomList'
SPEC = {'args': {'0': 'random_list'}, 'ret': 'random_list', 'special': 'random_list'}
CASES = [([[[3, None], [7, 3], [4, 0], [5, 1]]], [[3, None], [7, 3], [4, 0], [5, 1]]),
 ([[[1, None], [2, 2], [3, 2]]], [[1, None], [2, 2], [3, 2]])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('empty', [[]], []),
 ('single-no-random', [[[1, None]]], [[1, None]]),
 ('single-self-random', [[[1, 0]]], [[1, 0]]),
 ('all-random-to-last', [[[1, 2], [2, 2], [3, 2]]], [[1, 2], [2, 2], [3, 2]]),
 ('same-values', [[[5, 1], [5, 0], [5, None]]], [[5, 1], [5, 0], [5, None]]),
 ('random1',
  [[[-5, 2],
    [-7, None],
    [-3, 5],
    [-7, 1],
    [-5, None],
    [-6, None],
    [-7, 4],
    [-10, 8],
    [6, 3],
    [7, 3]]],
  [[-5, 2],
   [-7, None],
   [-3, 5],
   [-7, 1],
   [-5, None],
   [-6, None],
   [-7, 4],
   [-10, 8],
   [6, 3],
   [7, 3]]),
 ('random2',
  [[[-7, 5], [-7, 4], [4, 5], [-7, 2], [-1, None], [-1, 0], [-4, 3], [-8, 2], [10, 0], [6, 9]]],
  [[-7, 5], [-7, 4], [4, 5], [-7, 2], [-1, None], [-1, 0], [-4, 3], [-8, 2], [10, 0], [6, 9]]),
 ('random3',
  [[[-8, 2], [-1, None], [-1, 0], [5, 7], [0, 4], [-10, 4], [-10, 7], [-8, 4], [-4, 4]]],
  [[-8, 2], [-1, None], [-1, 0], [5, 7], [0, 4], [-10, 4], [-10, 7], [-8, 4], [-4, 4]]),
 ('random4', [[[-2, 1], [10, None], [3, 0], [10, 0]]], [[-2, 1], [10, None], [3, 0], [10, 0]]),
 ('random5',
  [[[5, 8], [0, 4], [2, 5], [-9, 8], [-8, 7], [-3, 3], [-4, 3], [4, 7], [-5, 5], [9, 6]]],
  [[5, 8], [0, 4], [2, 5], [-9, 8], [-8, 7], [-3, 3], [-4, 3], [4, 7], [-5, 5], [9, 6]]),
 ('random6',
  [[[-9, 6], [-4, 5], [5, 4], [-2, 3], [6, 6], [4, 2], [2, 5], [-6, 7], [-7, 1]]],
  [[-9, 6], [-4, 5], [5, 4], [-2, 3], [6, 6], [4, 2], [2, 5], [-6, 7], [-7, 1]]),
 ('random7',
  [[[-1, 2], [10, 0], [-6, 3], [-9, 0], [-7, 8], [-8, 6], [3, 2], [5, 8], [-1, 4], [-8, 1]]],
  [[-1, 2], [10, 0], [-6, 3], [-9, 0], [-7, 8], [-8, 6], [3, 2], [5, 8], [-1, 4], [-8, 1]]),
 ('random8',
  [[[-8, 3], [4, 8], [-5, 4], [9, 7], [-5, 7], [6, None], [2, 2], [-8, 7], [-9, 7]]],
  [[-8, 3], [4, 8], [-5, 4], [9, 7], [-5, 7], [6, None], [2, 2], [-8, 7], [-9, 7]]),
 ('random9', [[[8, 0]]], [[8, 0]]),
 ('random10',
  [[[1, 3], [5, 0], [1, 3], [-5, 1], [1, 1], [3, 2], [0, 6]]],
  [[1, 3], [5, 0], [1, 3], [-5, 1], [1, 1], [3, 2], [0, 6]])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
