"""Autotests for 122. Maximum Subarray, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'maxSubArray'
SPEC = {}
CASES = [([[2, -3, 4, -2, 2, 1, -1, 4]], 8), ([[-1]], -1)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
