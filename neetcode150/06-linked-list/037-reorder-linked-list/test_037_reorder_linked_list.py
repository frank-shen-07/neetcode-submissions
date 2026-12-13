"""Autotests for 037. Reorder Linked List, built from the examples on the NeetCode problem page.

The list is checked after your method changes it in place.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'reorderList'
SPEC = {'args': {'0': 'linked'}, 'inplace': 0}
CASES = [([[2, 4, 6, 8]], [2, 8, 4, 6]), ([[2, 4, 6, 8, 10]], [2, 10, 4, 8, 6])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
