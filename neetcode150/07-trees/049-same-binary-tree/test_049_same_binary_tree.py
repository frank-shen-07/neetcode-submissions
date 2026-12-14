"""Autotests for 049. Same Binary Tree, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'isSameTree'
SPEC = {'args': {'0': 'tree', '1': 'tree'}}
CASES = [([[1, 2, 3], [1, 2, 3]], True), ([[4, 7], [4, None, 7]], False), ([[1, 2, 3], [1, 3, 2]], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('both-empty', [[], []], True),
 ('one-empty', [[1], []], False),
 ('diff-values', [[1, 2], [1, 3]], False),
 ('mirror', [[1, 2, 3], [1, 3, 2]], False),
 ('same-deep', [[1, 2, None, 3, None, 4], [1, 2, None, 3, None, 4]], True),
 ('same-values-diff-shape', [[1, 1], [1, None, 1]], False),
 ('random1', [[0, 1, 3, 2, 2, None, 1, None, None, None, None, None, 0], []], False),
 ('random2', [[0], [0]], True),
 ('random3', [[3, 2, 2, 2, None, 0], [0]], False),
 ('random4', [[3, None, 0, 1], [1]], False),
 ('random5', [[1, 0], [1, 0]], True),
 ('random6', [[0, 3, None, 2, 0, 2, None, 3, None, 3], [2, 2, 2, None, 0, 3]], False),
 ('random7', [[3, 3, 0, None, None, 2], [3, 3, 0, None, None, 2]], True),
 ('random8', [[2, 3, 3, None, None, 2, 2, 3], [2, 3, 3, None, None, 2, 2, 3]], True),
 ('random9', [[0], [1, 3, 0, 1, None, None, None, 1, None, 3]], False),
 ('random10', [[1, 1, None, None, 3, None, 3], [1, 1, None, None, 3, None, 3]], True)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
