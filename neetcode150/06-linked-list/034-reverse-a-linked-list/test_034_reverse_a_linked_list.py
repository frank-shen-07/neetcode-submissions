"""Autotests for 034. Reverse Linked List, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'reverseList'
SPEC = {'args': {'0': 'linked'}, 'ret': 'linked'}
CASES = [([[0, 1, 2, 3]], [3, 2, 1, 0]), ([[]], [])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[1]], [1]),
 ('two', [[1, 2]], [2, 1]),
 ('duplicates', [[1, 1, 2, 2]], [2, 2, 1, 1]),
 ('negatives', [[-1, -2, -3]], [-3, -2, -1]),
 ('random1', [[10]], [10]),
 ('random2', [[-8, -7]], [-7, -8]),
 ('random3',
  [[-8, -3, 2, -3, -5, 1, 0, -10, -5, -9, -1, 8]],
  [8, -1, -9, -5, -10, 0, 1, -5, -3, 2, -3, -8]),
 ('random4',
  [[-3, 5, 4, -6, -7, -3, -3, 10, -7, 7, 2, 4, 10, 1]],
  [1, 10, 4, 2, 7, -7, 10, -3, -3, -7, -6, 4, 5, -3]),
 ('random5', [[-10]], [-10]),
 ('random6', [[-3, 0, -10, 3, -4, 9, -5, 9]], [9, -5, 9, -4, 3, -10, 0, -3]),
 ('random7', [[8, -7, 3, 9, 9]], [9, 9, 3, -7, 8]),
 ('random8',
  [[-2, 2, 4, 2, -10, -4, -10, 9, 3, -4, -4, 7, -6, 2]],
  [2, -6, 7, -4, -4, 3, 9, -10, -4, -10, 2, 4, 2, -2]),
 ('random9', [[-7, -9, 3, 2]], [2, 3, -9, -7]),
 ('random10', [[9, -9, 8, 1, -9, 10, -8, -4, 10]], [10, -4, -8, 10, -9, 1, 8, -9, 9])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
