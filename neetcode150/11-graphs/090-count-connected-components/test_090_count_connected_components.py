"""Autotests for 090. Number of Connected Components in an Undirected Graph, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'countComponents'
SPEC = {}
CASES = [([5, [[0, 1], [1, 2], [3, 4]]], 2), ([5, [[0, 1], [1, 2], [2, 3], [3, 4]]], 1)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
