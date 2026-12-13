"""Autotests for 094. Reconstruct Flight Path, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'findItinerary'
SPEC = {}
CASES = [([[['BUF', 'HOU'], ['HOU', 'SEA'], ['JFK', 'BUF']]], ['JFK', 'BUF', 'HOU', 'SEA']),
 ([[['HOU', 'JFK'], ['SEA', 'JFK'], ['JFK', 'SEA'], ['JFK', 'HOU']]],
  ['JFK', 'HOU', 'JFK', 'SEA', 'JFK'])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
