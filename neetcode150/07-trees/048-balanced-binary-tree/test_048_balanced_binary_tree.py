"""Autotests for 048. Balanced Binary Tree, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'isBalanced'
SPEC = {'args': {'0': 'tree'}}
CASES = [([[1, 2, 3, None, None, 4]], True), ([[1, 2, 3, None, None, 4, None, 5]], False), ([[]], True)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
