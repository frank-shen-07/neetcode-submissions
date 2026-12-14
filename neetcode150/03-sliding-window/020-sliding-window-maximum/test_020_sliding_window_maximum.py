"""Autotests for 020. Sliding Window Maximum, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'maxSlidingWindow'
SPEC = {}
CASES = [([[1, 2, 1, 0, 4, 2, 6], 3], [2, 2, 4, 4, 6])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
