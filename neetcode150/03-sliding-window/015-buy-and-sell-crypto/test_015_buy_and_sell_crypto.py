"""Autotests for 015. Best Time to Buy and Sell Stock, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'maxProfit'
SPEC = {}
CASES = [([[10, 1, 5, 6, 7, 1]], 6), ([[10, 8, 7, 5, 2]], 0)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
