"""Autotests for 030. Find Minimum in Rotated Sorted Array, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'findMin'
SPEC = {}
CASES = [([[3, 4, 5, 6, 1, 2]], 1), ([[4, 5, 0, 1, 2, 3]], 0), ([[4, 5, 6, 7]], 4)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
