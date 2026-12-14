"""Autotests for 095. Min Cost to Connect Points, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'minCostConnectPoints'
SPEC = {}
CASES = [([[[0, 0], [2, 2], [3, 3], [2, 4], [4, 2]]], 10)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
