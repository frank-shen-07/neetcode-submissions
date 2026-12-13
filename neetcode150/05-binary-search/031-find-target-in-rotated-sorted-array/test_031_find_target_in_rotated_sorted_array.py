"""Autotests for 031. Search in Rotated Sorted Array, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'search'
SPEC = {}
CASES = [([[3, 4, 5, 6, 1, 2], 1], 4), ([[3, 5, 6, 0, 1, 2], 4], -1)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
