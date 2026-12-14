"""Autotests for 073. Word Search, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'exist'
SPEC = {}
CASES = [([[['A', 'B', 'C', 'D'], ['S', 'A', 'A', 'T'], ['A', 'C', 'A', 'E']], 'CAT'], True),
 ([[['A', 'B', 'C', 'D'], ['S', 'A', 'A', 'T'], ['A', 'C', 'A', 'E']], 'BAT'], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
