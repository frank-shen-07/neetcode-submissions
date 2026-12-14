"""Autotests for 016. Longest Substring Without Repeating Characters, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'lengthOfLongestSubstring'
SPEC = {}
CASES = [(['zxyzxyz'], 3), (['xxxx'], 1)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
