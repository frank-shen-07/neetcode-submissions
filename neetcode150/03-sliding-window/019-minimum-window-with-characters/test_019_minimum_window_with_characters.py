"""Autotests for 019. Minimum Window Substring, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'minWindow'
SPEC = {}
CASES = [(['OUZODYXAZV', 'XYZ'], 'YXAZ'), (['xyz', 'xyz'], 'xyz'), (['x', 'xy'], '')]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
