"""Autotests for 003. Two Sum, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'twoSum'
SPEC = {}
CASES = [([[3, 4, 5, 6], 7], [0, 1]), ([[4, 5, 6], 10], [0, 2]), ([[5, 5], 10], [0, 1])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
