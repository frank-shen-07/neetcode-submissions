"""Autotests for 039. Copy Linked List with Random Pointer, built from the examples on the NeetCode problem page.

Checks the copy's values and random links, and that no original node is reused.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'copyRandomList'
SPEC = {'args': {'0': 'random_list'}, 'ret': 'random_list', 'special': 'random_list'}
CASES = [([[[3, None], [7, 3], [4, 0], [5, 1]]], [[3, None], [7, 3], [4, 0], [5, 1]]),
 ([[[1, None], [2, 2], [3, 2]]], [[1, None], [2, 2], [3, 2]])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
