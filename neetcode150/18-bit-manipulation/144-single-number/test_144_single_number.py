"""Autotests for 144. Single Number, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'singleNumber'
SPEC = {}
CASES = [([[3, 2, 3]], 2), ([[7, 6, 6, 7, 8]], 8)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
