"""Autotests for 098. Cheapest Flights Within K Stops, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'findCheapestPrice'
SPEC = {}
CASES = [([4, [[0, 1, 200], [1, 2, 100], [1, 3, 300], [2, 3, 100]], 0, 3, 1], 500),
 ([3, [[1, 0, 100], [1, 2, 200], [0, 2, 100]], 1, 2, 1], 200)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
