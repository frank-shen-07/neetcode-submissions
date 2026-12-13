"""Autotests for 106. Coin Change, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'coinChange'
SPEC = {}
CASES = [([[1, 5, 10], 12], 3), ([[2], 3], -1), ([[1], 0], 0)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
