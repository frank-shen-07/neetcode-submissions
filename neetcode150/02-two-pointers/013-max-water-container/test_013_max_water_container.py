"""Autotests for 013. Container With Most Water, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'maxArea'
SPEC = {}
CASES = [([[1, 7, 2, 5, 4, 7, 3, 6]], 36), ([[2, 2, 2]], 4)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
