"""Autotests for 133. Meeting Rooms, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'canAttendMeetings'
SPEC = {'args': {'0': 'intervals'}}
CASES = [([[[0, 30], [5, 10], [15, 20]]], False), ([[[5, 8], [9, 15]]], True)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
