"""Autotests for 033. Median of Two Sorted Arrays, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'findMedianSortedArrays'
SPEC = {'mode': 'float'}
CASES = [([[1, 2], [3]], 2.0), ([[1, 3], [2, 4]], 2.5)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
