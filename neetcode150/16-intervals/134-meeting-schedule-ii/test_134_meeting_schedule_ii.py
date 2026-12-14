"""Autotests for 134. Meeting Rooms II, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'minMeetingRooms'
SPEC = {'args': {'0': 'intervals'}}
CASES = [([[[0, 40], [5, 10], [15, 20]]], 2), ([[[4, 9]]], 1)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
