"""Autotests for 118. Distinct Subsequences, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'numDistinct'
SPEC = {}
CASES = [(['caaat', 'cat'], 3), (['xxyxy', 'xy'], 5)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
