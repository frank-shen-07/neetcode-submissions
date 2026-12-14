"""Autotests for 054. Count Good Nodes in Binary Tree, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'goodNodes'
SPEC = {'args': {'0': 'tree'}}
CASES = [([[2, 1, 1, 3, None, 1, 5]], 3), ([[1, 2, -1, 3, 4]], 4)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
