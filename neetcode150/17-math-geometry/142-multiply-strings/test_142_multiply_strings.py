"""Autotests for 142. Multiply Strings, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'multiply'
SPEC = {}
CASES = [(['3', '4'], '12'), (['111', '222'], '24642')]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
