"""Autotests for 050. Subtree of Another Tree, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'isSubtree'
SPEC = {'args': {'0': 'tree', '1': 'tree'}}
CASES = [([[1, 2, 3, 4, 5], [2, 4, 5]], True), ([[1, 2, 3, 4, 5, None, None, 6], [2, 4, 5]], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
