"""Autotests for 051. Lowest Common Ancestor in Binary Search Tree, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'lowestCommonAncestor'
SPEC = {'special': 'lca'}
CASES = [([[5, 3, 8, 1, 4, 7, 9, None, 2], 3, 8], 5), ([[5, 3, 8, 1, 4, 7, 9, None, 2], 3, 4], 3)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
