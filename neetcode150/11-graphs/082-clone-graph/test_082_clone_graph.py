"""Autotests for 082. Clone Graph, built from the examples on the NeetCode problem page.

Checks the copy's adjacency list, and that no original node is reused.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'cloneGraph'
SPEC = {'args': {'0': 'graph'}, 'ret': 'graph', 'special': 'graph'}
CASES = [([[[2], [1, 3], [2]]], [[2], [1, 3], [2]]), ([[[]]], [[]]), ([[]], [])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
