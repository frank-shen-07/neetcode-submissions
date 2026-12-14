"""Autotests for 025. Car Fleet, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'carFleet'
SPEC = {}
CASES = [([10, [1, 4], [3, 2]], 1), ([10, [4, 1, 0, 7], [2, 2, 1, 1]], 3)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
