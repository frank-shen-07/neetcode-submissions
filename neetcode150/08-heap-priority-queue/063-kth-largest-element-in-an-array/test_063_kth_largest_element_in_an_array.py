"""Autotests for 063. Kth Largest Element in an Array, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'findKthLargest'
SPEC = {}
CASES = [([[2, 3, 1, 5, 4], 2], 4), ([[2, 3, 1, 1, 5, 5, 4], 3], 4)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
