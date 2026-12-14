"""Autotests for 069. Combination Sum II, built from the examples on the NeetCode problem page.

Combinations may be in any order.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'combinationSum2'
SPEC = {'mode': 'unordered_deep'}
CASES = [([[9, 2, 2, 4, 6, 1, 5], 8], [[1, 2, 5], [2, 2, 4], [2, 6]]),
 ([[1, 2, 3, 4, 5], 7], [[1, 2, 4], [2, 5], [3, 4]])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
