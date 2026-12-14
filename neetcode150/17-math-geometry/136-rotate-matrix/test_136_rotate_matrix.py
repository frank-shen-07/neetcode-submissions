"""Autotests for 136. Rotate Image, built from the examples on the NeetCode problem page.

The matrix is checked after your method changes it in place.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'rotate'
SPEC = {'inplace': 0}
CASES = [([[[1, 2], [3, 4]]], [[3, 1], [4, 2]]),
 ([[[1, 2, 3], [4, 5, 6], [7, 8, 9]]], [[7, 4, 1], [8, 5, 2], [9, 6, 3]])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
