"""Autotests for 071. Subsets II, built from the examples on the NeetCode problem page.

Subsets may be in any order.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'subsetsWithDup'
SPEC = {'mode': 'unordered_deep'}
CASES = [([[1, 2, 1]], [[], [1], [1, 2], [1, 1], [1, 2, 1], [2]]), ([[7, 7]], [[], [7], [7, 7]])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
