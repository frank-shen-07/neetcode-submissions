"""Autotests for 028. Search a 2D Matrix, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'searchMatrix'
SPEC = {}
CASES = [([[[1, 2, 4, 8], [10, 11, 12, 13], [14, 20, 30, 40]], 10], True),
 ([[[1, 2, 4, 8], [10, 11, 12, 13], [14, 20, 30, 40]], 15], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
