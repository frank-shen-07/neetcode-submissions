"""Autotests for 102. House Robber II, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'rob'
SPEC = {}
CASES = [([[3, 4, 3]], 4), ([[2, 9, 8, 3, 6]], 15)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
