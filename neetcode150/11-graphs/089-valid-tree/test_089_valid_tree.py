"""Autotests for 089. Graph Valid Tree, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'validTree'
SPEC = {}
CASES = [([5, [[0, 1], [0, 2], [0, 3], [1, 4]]], True),
 ([5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
