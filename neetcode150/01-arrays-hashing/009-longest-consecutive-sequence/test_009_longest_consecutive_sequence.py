"""Autotests for 009. Longest Consecutive Sequence, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'longestConsecutive'
SPEC = {}
CASES = [([[2, 20, 4, 10, 3, 4, 5]], 4), ([[0, 3, 2, 5, 4, 6, 1, 1]], 7)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
