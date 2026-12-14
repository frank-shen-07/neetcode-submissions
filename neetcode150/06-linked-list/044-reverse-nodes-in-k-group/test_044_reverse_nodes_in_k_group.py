"""Autotests for 044. Reverse Nodes in K-Group, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'reverseKGroup'
SPEC = {'args': {'0': 'linked'}, 'ret': 'linked'}
CASES = [([[1, 2, 3, 4, 5, 6], 3], [3, 2, 1, 6, 5, 4]), ([[1, 2, 3, 4, 5], 3], [3, 2, 1, 4, 5])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
