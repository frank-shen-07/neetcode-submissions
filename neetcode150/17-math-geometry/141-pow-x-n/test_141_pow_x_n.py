"""Autotests for 141. Pow(x, n), built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'myPow'
SPEC = {'mode': 'float'}
CASES = [([2.0, 5], 32.0), ([1.1, 10], 2.59374), ([2.0, -3], 0.125)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
