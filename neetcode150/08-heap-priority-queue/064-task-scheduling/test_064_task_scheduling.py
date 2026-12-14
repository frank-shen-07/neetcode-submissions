"""Autotests for 064. Task Scheduler, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'leastInterval'
SPEC = {}
CASES = [([['X', 'X', 'Y', 'Y'], 2], 5), ([['A', 'A', 'A', 'B', 'C'], 3], 9)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
