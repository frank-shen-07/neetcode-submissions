"""Autotests for 050. Subtree of Another Tree, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'isSubtree'
SPEC = {'args': {'0': 'tree', '1': 'tree'}}
CASES = [([[1, 2, 3, 4, 5], [2, 4, 5]], True), ([[1, 2, 3, 4, 5, None, None, 6], [2, 4, 5]], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('same-tree', [[1, 2, 3], [1, 2, 3]], True),
 ('leaf', [[1, 2, 3], [3]], True),
 ('single-mismatch', [[1], [2]], False),
 ('same-values-extra-child', [[1, 1], [1]], True),
 ('prefix-not-subtree', [[3, 4, 5, 1, 2, None, None, None, None, 0], [4, 1, 2]], False),
 ('deep-match', [[1, None, 2, None, 3, None, 4], [3, None, 4]], True),
 ('random1', [[3, 3, 1, None, 2, None, None, None, 0, 0], [2, None, 0, 0]], True),
 ('random2', [[2, None, 2, None, 1, 3, 2, None, 3], [1, 2, 2, None, 3]], False),
 ('random3', [[1, 2, 1, 0, 2, None, None, 1, 0, None, 3, 1, None, None, 3], [1]], True),
 ('random4', [[2, 3, 2, 1, 0, None, None, None, None, None, 1, 3, 3], [2]], True),
 ('random5', [[3, 3, 3, None, None, None, 1, 2], [1, 2]], True),
 ('random6', [[0, 3, 3, None, None, 2, 0], [0, 3, 3, None, None, 2, 0]], True),
 ('random7', [[0, 1, 2, 2, 0, 0, None, 2, None, None, None, None, None, 0], [2, 0]], True),
 ('random8',
  [[2, 3, 3, 1, None, None, None, 3, 1, 2, 1, 3, None, None, None, 2], [0, 3, None, None, 0]],
  False),
 ('random9',
  [[3, 2, 1, None, 2, 2, None, 3, None, 3, None, None, None, 2, 2], [1, 3, 0, None, 0]],
  False),
 ('random10',
  [[1, None, 2, 3, 0, 0, 1, None, None, None, 0, None, 2, None, 2, None, None, None, 0], [1]],
  False)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
