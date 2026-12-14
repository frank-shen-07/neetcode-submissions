"""Autotests for 005. Top K Frequent Elements, built from the examples on the NeetCode problem page.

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
