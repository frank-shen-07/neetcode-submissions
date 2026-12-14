"""Autotests for 038. Remove Nth Node From End of List, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'removeNthFromEnd'
SPEC = {'args': {'0': 'linked'}, 'ret': 'linked'}
CASES = [([[1, 2, 3, 4], 2], [1, 2, 4]), ([[5], 1], []), ([[1, 2], 2], [2])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('remove-last', [[1, 2, 3], 1], [1, 2]),
 ('remove-head', [[1, 2, 3], 3], [2, 3]),
 ('two-remove-last', [[1, 2], 1], [1]),
 ('middle', [[1, 2, 3, 4, 5], 3], [1, 2, 4, 5]),
 ('duplicates', [[7, 7, 7], 2], [7, 7]),
 ('random1', [[2, 8], 1], [2]),
 ('random2', [[11, 15], 1], [11]),
 ('random3', [[14, 4, 1, 1, 19, 9, 8, 2], 2], [14, 4, 1, 1, 19, 9, 2]),
 ('random4', [[20, 20, 16, 15, 11, 12, 15], 3], [20, 20, 16, 15, 12, 15]),
 ('random5', [[5, 19], 2], [19]),
 ('random6', [[5, 20, 7, 7], 4], [20, 7, 7]),
 ('random7',
  [[10, 0, 3, 0, 8, 15, 9, 17, 20, 10, 4, 8], 10],
  [10, 0, 0, 8, 15, 9, 17, 20, 10, 4, 8]),
 ('random8', [[0, 8, 12, 17], 4], [8, 12, 17]),
 ('random9', [[1, 3, 4, 13, 3], 2], [1, 3, 4, 3]),
 ('random10', [[13, 16, 8, 13, 11, 19, 5, 12, 3, 1, 0], 5], [13, 16, 8, 13, 11, 19, 12, 3, 1, 0])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
