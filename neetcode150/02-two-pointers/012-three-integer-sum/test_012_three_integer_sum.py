"""Autotests for 012. 3Sum, built from the examples on the NeetCode problem page.

Triplets may be in any order.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'threeSum'
SPEC = {'mode': 'unordered_deep'}
CASES = [([[-1, 0, 1, 2, -1, -4]], [[-1, -1, 2], [-1, 0, 1]]),
 ([[0, 1, 1]], []),
 ([[0, 0, 0]], [[0, 0, 0]])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
