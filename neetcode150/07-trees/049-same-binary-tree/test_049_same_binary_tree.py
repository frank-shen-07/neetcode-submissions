"""Autotests for 049. Same Binary Tree, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'isSameTree'
SPEC = {'args': {'0': 'tree', '1': 'tree'}}
CASES = [([[1, 2, 3], [1, 2, 3]], True), ([[4, 7], [4, None, 7]], False), ([[1, 2, 3], [1, 3, 2]], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
