"""Autotests for 026. Largest Rectangle In Histogram, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'largestRectangleArea'
SPEC = {}
CASES = [([[7, 1, 7, 2, 2, 4]], 8), ([[1, 3, 7]], 7)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
