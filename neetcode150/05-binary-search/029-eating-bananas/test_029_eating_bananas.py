"""Autotests for 029. Koko Eating Bananas, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'minEatingSpeed'
SPEC = {}
CASES = [([[1, 4, 3, 2], 9], 2), ([[25, 10, 23, 4], 4], 25)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
