"""Autotests for 088. Course Schedule II, built from the examples on the NeetCode problem page.

Any valid course order is accepted.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'findOrder'
SPEC = {'special': 'course_order'}
CASES = [([3, [[1, 0]]], [0, 1, 2]), ([3, [[0, 1], [1, 2], [2, 0]]], [])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
