"""Autotests for 038. Remove Nth Node From End of List, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'removeNthFromEnd'
SPEC = {'args': {'0': 'linked'}, 'ret': 'linked'}
CASES = [([[1, 2, 3, 4], 2], [1, 2, 4]), ([[5], 1], []), ([[1, 2], 2], [2])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
