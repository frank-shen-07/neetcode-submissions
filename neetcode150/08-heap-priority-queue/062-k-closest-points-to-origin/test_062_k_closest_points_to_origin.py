"""Autotests for 062. K Closest Points to Origin, built from the examples on the NeetCode problem page.

Points may be in any order.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'kClosest'
SPEC = {'mode': 'unordered'}
CASES = [([[[0, 2], [2, 2]], 1], [[0, 2]]), ([[[0, 2], [2, 0], [2, 2]], 2], [[0, 2], [2, 0]])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
