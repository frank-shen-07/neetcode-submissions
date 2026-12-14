"""Autotests for 093. Network Delay Time, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'networkDelayTime'
SPEC = {}
CASES = [([[[1, 2, 1], [2, 3, 1], [1, 4, 4], [3, 4, 1]], 4, 1], 3), ([[[1, 2, 1], [2, 3, 1]], 3, 2], -1)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
