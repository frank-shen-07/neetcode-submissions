"""Autotests for 068. Combination Sum, built from the examples on the NeetCode problem page.

Combinations may be in any order.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'combinationSum'
SPEC = {'mode': 'unordered_deep'}
CASES = [([[2, 5, 6, 9], 9], [[2, 2, 5], [9]]),
 ([[3, 4, 5], 16], [[3, 3, 3, 3, 4], [3, 3, 5, 5], [4, 4, 4, 4], [3, 4, 4, 5]]),
 ([[3], 5], [])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
