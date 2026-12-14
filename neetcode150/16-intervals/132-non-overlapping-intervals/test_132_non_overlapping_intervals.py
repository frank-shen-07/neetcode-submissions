"""Autotests for 132. Non-overlapping Intervals, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'eraseOverlapIntervals'
SPEC = {}
CASES = [([[[1, 2], [2, 4], [1, 4]]], 1), ([[[1, 2], [2, 4]]], 0)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
