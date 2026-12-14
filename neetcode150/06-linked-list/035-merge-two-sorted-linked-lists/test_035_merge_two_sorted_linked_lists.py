"""Autotests for 035. Merge Two Sorted Linked Lists, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'mergeTwoLists'
SPEC = {'args': {'0': 'linked', '1': 'linked'}, 'ret': 'linked'}
CASES = [([[1, 2, 4], [1, 3, 5]], [1, 1, 2, 3, 4, 5]), ([[], [1, 2]], [1, 2]), ([[], []], [])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('second-empty', [[1, 2], []], [1, 2]),
 ('both-single', [[1], [2]], [1, 2]),
 ('equal-values', [[1, 1], [1, 1]], [1, 1, 1, 1]),
 ('all-first-smaller', [[1, 2, 3], [4, 5, 6]], [1, 2, 3, 4, 5, 6]),
 ('all-second-smaller', [[4, 5, 6], [1, 2, 3]], [1, 2, 3, 4, 5, 6]),
 ('negatives', [[-10, -5, 0], [-7, 3]], [-10, -7, -5, 0, 3]),
 ('random1',
  [[-10, -9, -8, -6, -5, -2, 2], [-10, -3, -3, -2, -1, 0, 2, 8]],
  [-10, -10, -9, -8, -6, -5, -3, -3, -2, -2, -1, 0, 2, 2, 8]),
 ('random2', [[-5, -3, 2, 2, 5], []], [-5, -3, 2, 2, 5]),
 ('random3', [[7, 9], [-10, -10, -6, -4]], [-10, -10, -6, -4, 7, 9]),
 ('random4', [[9], [-3, 2, 5, 7, 8]], [-3, 2, 5, 7, 8, 9]),
 ('random5', [[-5, -5, 1, 3], []], [-5, -5, 1, 3]),
 ('random6', [[], [-9, -6, -2, 2]], [-9, -6, -2, 2]),
 ('random7', [[-10, -7, -6, -5, -2, 0, 10], [-5, -4]], [-10, -7, -6, -5, -5, -4, -2, 0, 10]),
 ('random8', [[], [-8]], [-8]),
 ('random9', [[-6, -3, 4, 9], [-9, 0, 3, 7, 9]], [-9, -6, -3, 0, 3, 4, 7, 9, 9]),
 ('random10', [[4, 6, 8], []], [4, 6, 8])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
