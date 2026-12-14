"""Autotests for 027. Binary Search, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'search'
SPEC = {}
CASES = [([[-1, 0, 2, 4, 6, 8], 4], 3), ([[-1, 0, 2, 4, 6, 8], 3], -1)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
