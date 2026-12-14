"""Autotests for 125. Gas Station, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'canCompleteCircuit'
SPEC = {}
CASES = [([[1, 2, 3, 4], [2, 2, 4, 1]], 3), ([[1, 2, 3], [2, 3, 2]], -1)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single-ok', [[5], [4]], 0),
 ('single-fail', [[4], [5]], -1),
 ('start-at-last', [[1, 1, 5], [2, 2, 2]], 2),
 ('classic', [[1, 2, 3, 4, 5], [3, 4, 5, 1, 2]], 3),
 ('classic-fail', [[2, 3, 4], [3, 4, 3]], -1),
 ('random1', [[6, 5, 2, 1, 6, 0], [5, 4, 5, 3, 0, 1]], 4),
 ('random2', [[6, 0], [4, 6]], -1),
 ('random3', [[4, 2, 3, 6], [6, 4, 3, 4]], -1),
 ('random4', [[0, 0, 6, 3], [1, 5, 3, 6]], -1),
 ('random5', [[3, 4, 0, 0, 2, 4, 4], [5, 2, 2, 6, 2, 3, 3]], -1),
 ('random6', [[3], [2]], 0),
 ('random7', [[2, 0, 5, 2], [0, 6, 4, 5]], -1),
 ('random8', [[4], [5]], -1),
 ('random9', [[6, 3, 5, 3, 6], [6, 3, 6, 3, 6]], -1),
 ('random10', [[3, 6, 6, 3, 6, 1, 1], [6, 4, 6, 5, 0, 5, 5]], -1)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
