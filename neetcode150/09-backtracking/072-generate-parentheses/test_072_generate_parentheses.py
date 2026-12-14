"""Autotests for 072. Generate Parentheses, built from the examples on the NeetCode problem page.

Strings may be in any order.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'generateParenthesis'
SPEC = {'mode': 'unordered'}
CASES = [([1], ['()']), ([3], ['((()))', '(()())', '(())()', '()(())', '()()()'])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
