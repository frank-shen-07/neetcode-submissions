"""Autotests for 097. Alien Dictionary, built from the examples on the NeetCode problem page.

Any valid letter order is accepted.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'foreignDictionary'
SPEC = {'special': 'alien'}
CASES = [([['z', 'o']], 'zo'), ([['hrn', 'hrf', 'er', 'enn', 'rfnn']], 'hernf'), ([['abc', 'ab']], '')]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
