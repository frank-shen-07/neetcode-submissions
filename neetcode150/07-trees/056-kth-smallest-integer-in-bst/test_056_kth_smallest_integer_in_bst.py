"""Autotests for 056. Kth Smallest Integer in BST, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'kthSmallest'
SPEC = {'args': {'0': 'tree'}}
CASES = [([[2, 1, 3], 1], 1), ([[4, 3, 5, 2, None], 4], 5)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
