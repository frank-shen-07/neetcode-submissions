"""Autotests for 112. Longest Common Subsequence, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'longestCommonSubsequence'
SPEC = {}
CASES = [(['cat', 'crabt'], 3), (['abcd', 'abcd'], 4), (['abcd', 'efgh'], 0)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
