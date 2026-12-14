"""Autotests for 116. Interleaving String, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'isInterleave'
SPEC = {}
CASES = [(['aaaa', 'bbbb', 'aabbbbaa'], True), (['', '', ''], True), (['abc', 'xyz', 'abxzcy'], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
