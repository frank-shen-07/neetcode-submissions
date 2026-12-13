"""Autotests for 014. Trapping Rain Water, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'trap'
SPEC = {}
CASES = [([[0, 2, 0, 3, 1, 0, 1, 3, 2, 1]], 9)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
