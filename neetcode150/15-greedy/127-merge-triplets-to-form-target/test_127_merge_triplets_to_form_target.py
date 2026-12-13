"""Autotests for 127. Merge Triplets to Form Target, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'mergeTriplets'
SPEC = {}
CASES = [([[[1, 2, 3], [7, 1, 1]], [7, 2, 3]], True),
 ([[[2, 5, 6], [1, 4, 4], [5, 7, 5]], [5, 4, 6]], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
