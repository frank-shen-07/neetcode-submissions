"""Autotests for 092. Word Ladder, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'ladderLength'
SPEC = {}
CASES = [(['cat', 'sag', ['bat', 'bag', 'sag', 'dag', 'dot']], 4),
 (['cat', 'sag', ['bat', 'bag', 'sat', 'dag', 'dot']], 0)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
