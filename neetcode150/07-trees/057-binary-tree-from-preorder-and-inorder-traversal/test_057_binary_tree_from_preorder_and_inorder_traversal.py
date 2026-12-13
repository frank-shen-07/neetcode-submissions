"""Autotests for 057. Construct Binary Tree from Preorder and Inorder Traversal, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'buildTree'
SPEC = {'ret': 'tree'}
CASES = [([[1, 2, 3, 4], [2, 1, 3, 4]], [1, 2, 3, None, None, None, 4]), ([[1], [1]], [1])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
