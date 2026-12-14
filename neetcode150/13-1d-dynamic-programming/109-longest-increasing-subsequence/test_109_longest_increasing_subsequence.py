"""Autotests for 109. Longest Increasing Subsequence, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'lengthOfLIS'
SPEC = {}
CASES = [([[9, 1, 4, 2, 3, 3, 7]], 4), ([[0, 3, 1, 3, 2, 3]], 4)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
