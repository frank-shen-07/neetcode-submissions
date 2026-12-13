"""Autotests for 041. Find the Duplicate Number, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'findDuplicate'
SPEC = {}
CASES = [([[1, 2, 3, 2, 2]], 2), ([[1, 2, 3, 4, 4]], 4)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
