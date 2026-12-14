"""Autotests for 121. Regular Expression Matching, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'isMatch'
SPEC = {}
CASES = [(['aa', '.b'], False), (['nnn', 'n*'], True), (['xyz', '.*z'], True)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
