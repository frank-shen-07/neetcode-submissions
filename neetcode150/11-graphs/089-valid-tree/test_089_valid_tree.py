"""Autotests for 089. Graph Valid Tree, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'validTree'
SPEC = {}
CASES = [([5, [[0, 1], [0, 2], [0, 3], [1, 4]]], True),
 ([5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single-node', [1, []], True),
 ('two-disconnected', [2, []], False),
 ('two-connected', [2, [[0, 1]]], True),
 ('triangle', [3, [[0, 1], [1, 2], [2, 0]]], False),
 ('right-count-but-cycle', [4, [[0, 1], [1, 2], [2, 0]]], False),
 ('star', [5, [[0, 1], [0, 2], [0, 3], [0, 4]]], True),
 ('random1', [6, [[4, 0], [0, 5], [2, 1]]], False),
 ('random2', [1, []], True),
 ('random3', [4, [[0, 3], [0, 1]]], False),
 ('random4', [2, [[0, 1]]], True),
 ('random5', [3, [[0, 2], [0, 1]]], True),
 ('random6', [6, [[0, 3], [3, 1], [2, 0], [5, 3], [4, 0]]], True),
 ('random7', [5, [[0, 1], [4, 3], [1, 2], [3, 2]]], True),
 ('random8', [3, [[1, 2], [0, 1], [0, 2]]], False),
 ('random9', [6, [[1, 0], [4, 1], [3, 4]]], False),
 ('random10', [4, [[0, 2], [1, 0], [3, 0]]], True)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
