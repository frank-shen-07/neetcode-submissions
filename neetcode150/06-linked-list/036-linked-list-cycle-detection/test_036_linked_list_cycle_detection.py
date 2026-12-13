"""Autotests for 036. Linked List Cycle Detection, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'hasCycle'
SPEC = {'args': {'0': 'linked'}, 'special': 'cycle'}
CASES = [([[1, 2, 3, 4], 1], True), ([[1, 2], -1], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
