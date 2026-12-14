"""Autotests for 007. Products of Array Except Self, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'productExceptSelf'
SPEC = {}
CASES = [([[1, 2, 4, 6]], [48, 24, 12, 8]), ([[-1, 0, 1, 2, 3]], [0, -6, 0, 0, 0])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
