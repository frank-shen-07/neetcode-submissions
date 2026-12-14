"""Autotests for 043. Merge K Sorted Linked Lists, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'mergeKLists'
SPEC = {'args': {'0': 'linked_many'}, 'ret': 'linked'}
CASES = [([[[1, 2, 4], [1, 3, 5], [3, 6]]], [1, 1, 2, 3, 3, 4, 5, 6]), ([[]], []), ([[[]]], [])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
