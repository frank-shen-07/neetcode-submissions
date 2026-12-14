"""Autotests for 138. Set Matrix Zeroes, built from the examples on the NeetCode problem page.

The matrix is checked after your method changes it in place.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'setZeroes'
SPEC = {'inplace': 0}
CASES = [([[[0, 1], [1, 0]]], [[0, 0], [0, 0]]),
 ([[[1, 2, 3], [4, 0, 5], [6, 7, 8]]], [[1, 0, 3], [0, 0, 0], [6, 0, 8]])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
