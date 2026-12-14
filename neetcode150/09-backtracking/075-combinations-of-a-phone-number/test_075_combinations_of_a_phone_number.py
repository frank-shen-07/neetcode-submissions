"""Autotests for 075. Letter Combinations of a Phone Number, built from the examples on the NeetCode problem page.

Combinations may be in any order.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'letterCombinations'
SPEC = {'mode': 'unordered'}
CASES = [(['34'], ['dg', 'dh', 'di', 'eg', 'eh', 'ei', 'fg', 'fh', 'fi']), ([''], [])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
