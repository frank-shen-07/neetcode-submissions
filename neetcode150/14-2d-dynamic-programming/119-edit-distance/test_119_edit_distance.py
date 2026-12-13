"""Autotests for 119. Edit Distance, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'minDistance'
SPEC = {}
CASES = [(['monkeys', 'money'], 2), (['neatcdee', 'neetcode'], 3)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
