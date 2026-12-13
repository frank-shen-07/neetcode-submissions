"""Autotests for 024. Daily Temperatures, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'dailyTemperatures'
SPEC = {}
CASES = [([[30, 38, 30, 36, 35, 40, 28]], [1, 4, 1, 2, 1, 0, 0]), ([[22, 21, 20]], [0, 0, 0])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
