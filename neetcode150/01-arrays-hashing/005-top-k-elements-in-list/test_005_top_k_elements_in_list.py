"""Autotests for 005. Top K Frequent Elements, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution.

The answer may be in any order.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'topKFrequent'
SPEC = {'mode': 'unordered'}
CASES = [([[1, 2, 2, 3, 3, 3], 2], [2, 3]), ([[7, 7], 1], [7])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[1], 1], [1]),
 ('k-equals-distinct', [[1, 1, 2, 3], 3], [1, 2, 3]),
 ('negatives', [[-1, -1, -2, 3], 1], [-1]),
 ('all-same', [[4, 4, 4], 1], [4]),
 ('zero-value', [[0, 0, 1, 2, 2, 2], 2], [2, 0]),
 ('clear-ranking', [[5, 5, 5, 5, 6, 6, 6, 7, 7, 8], 3], [5, 6, 7]),
 ('k-one-of-many', [[9, 1, 9, 2, 9, 3], 1], [9]),
 ('random1', [[1, 3, 1, 4, 5, -1, 0, 3, 5, -3, 2, -4, 4, 0, 0, -2], 1], [0]),
 ('random2', [[-1, 1, 4, 2, 2, 2, 0, 3, -1, 4], 1], [2]),
 ('random3', [[0], 1], [0]),
 ('random4', [[4, 0, -5, -5], 1], [-5]),
 ('random5', [[-3, -1, 2], 3], [-3, -1, 2]),
 ('random6', [[4, 0, 1, -2, 1, 1, 3, 3, 0, -4, -2, 5, -2], 4], [1, -2, 0, 3]),
 ('random7', [[1], 1], [1]),
 ('random8', [[2, 4, -3, -4, -5, 4, 3, 3, 3, -1, 1, 1], 8], [3, 4, 1, 2, -3, -4, -5, -1]),
 ('random9', [[1, 2, -1, 5, 5, 5, -4, -4], 2], [5, -4]),
 ('random10', [[0, 1, -4, -1, -2, -2, -2, -3], 1], [-2])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
