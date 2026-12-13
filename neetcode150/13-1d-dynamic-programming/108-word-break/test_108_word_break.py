"""Autotests for 108. Word Break, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'wordBreak'
SPEC = {}
CASES = [(['neetcode', ['neet', 'code']], True),
 (['applepenapple', ['apple', 'pen', 'ape']], True),
 (['catsincars', ['cats', 'cat', 'sin', 'in', 'car']], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
