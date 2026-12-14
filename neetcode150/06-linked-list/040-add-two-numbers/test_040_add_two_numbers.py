"""Autotests for 040. Add Two Numbers, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'addTwoNumbers'
SPEC = {'args': {'0': 'linked', '1': 'linked'}, 'ret': 'linked'}
CASES = [([[1, 2, 3], [4, 5, 6]], [5, 7, 9]), ([[9], [9]], [8, 1])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('zeros', [[0], [0]], [0]),
 ('carry-chain', [[9, 9, 9, 9], [1]], [0, 0, 0, 0, 1]),
 ('diff-lengths', [[1], [9, 9, 9]], [0, 0, 0, 1]),
 ('final-carry', [[5], [5]], [0, 1]),
 ('one-zero', [[0], [7, 3]], [7, 3]),
 ('long',
  [[9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9],
   [9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9]],
  [8, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 1]),
 ('random1', [[2, 9, 3, 5, 4], [4]], [6, 9, 3, 5, 4]),
 ('random2', [[4, 9, 2, 9, 6, 3], [5, 0, 8, 4]], [9, 9, 0, 4, 7, 3]),
 ('random3', [[1, 6, 5, 7, 9, 8], [6, 9, 0, 4, 9, 5, 7, 9]], [7, 5, 6, 1, 9, 4, 8, 9]),
 ('random4', [[9, 4, 0, 3, 8, 5], [6, 7, 9, 5, 5, 4, 8]], [5, 2, 0, 9, 3, 0, 9]),
 ('random5', [[8, 8], [3, 6, 2, 6, 8, 3]], [1, 5, 3, 6, 8, 3]),
 ('random6', [[6, 0, 3], [8, 6, 3, 8, 7, 4, 1, 3]], [4, 7, 6, 8, 7, 4, 1, 3]),
 ('random7', [[4, 6], [4, 4, 9, 7, 4, 8, 5, 9]], [8, 0, 0, 8, 4, 8, 5, 9]),
 ('random8', [[6, 9, 8, 9], [9, 5, 9, 8, 8, 6, 9]], [5, 5, 8, 8, 9, 6, 9]),
 ('random9', [[7, 2, 6, 5, 5], [7]], [4, 3, 6, 5, 5]),
 ('random10', [[6, 3, 5], [4, 4, 5, 8, 8]], [0, 8, 0, 9, 8])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
