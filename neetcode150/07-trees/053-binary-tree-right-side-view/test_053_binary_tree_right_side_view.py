"""Autotests for 053. Binary Tree Right Side View, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'rightSideView'
SPEC = {'args': {'0': 'tree'}}
CASES = [([[1, 2, 3, None, 4, None, 5]], [1, 3, 5]),
 ([[1, 2, 3, 4, None, None, None, 5]], [1, 3, 4, 5]),
 ([[1, None, 2]], [1, 2]),
 ([[]], [])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
