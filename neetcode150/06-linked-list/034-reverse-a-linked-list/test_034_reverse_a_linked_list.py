"""Autotests for 034. Reverse Linked List, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'reverseList'
SPEC = {'args': {'0': 'linked'}, 'ret': 'linked'}
CASES = [([[0, 1, 2, 3]], [3, 2, 1, 0]), ([[]], [])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
