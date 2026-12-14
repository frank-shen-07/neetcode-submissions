"""Autotests for 080. Number of Islands, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'numIslands'
SPEC = {}
CASES = [([[['0', '1', '1', '1', '0'],
    ['0', '1', '0', '1', '0'],
    ['1', '1', '0', '0', '0'],
    ['0', '0', '0', '0', '0']]],
  1),
 ([[['1', '1', '0', '0', '1'],
    ['1', '1', '0', '0', '1'],
    ['0', '0', '1', '0', '0'],
    ['0', '0', '0', '1', '1']]],
  4)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
