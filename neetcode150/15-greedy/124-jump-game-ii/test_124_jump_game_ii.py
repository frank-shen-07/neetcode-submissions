"""Autotests for 124. Jump Game II, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'jump'
SPEC = {}
CASES = [([[2, 4, 1, 1, 1, 1]], 2), ([[2, 1, 2, 1, 0]], 2)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
