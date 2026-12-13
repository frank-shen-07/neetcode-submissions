"""Autotests for 058. Binary Tree Maximum Path Sum, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'maxPathSum'
SPEC = {'args': {'0': 'tree'}}
CASES = [([[1, 2, 3]], 6), ([[-15, 10, 20, None, None, 15, 5, -5]], 40)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
