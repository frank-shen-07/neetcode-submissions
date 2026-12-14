"""Autotests for 091. Redundant Connection, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'findRedundantConnection'
SPEC = {}
CASES = [([[[1, 2], [1, 3], [3, 4], [2, 4]]], [2, 4]), ([[[1, 2], [1, 3], [1, 4], [3, 4], [4, 5]]], [3, 4])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
