"""Autotests for 084. Rotting Fruit, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'orangesRotting'
SPEC = {}
CASES = [([[[1, 1, 0], [0, 1, 1], [0, 1, 2]]], 4), ([[[1, 0, 1], [0, 2, 0], [1, 0, 1]]], -1)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('no-fresh', [[[0, 2]]], 0),
 ('all-empty', [[[0]]], 0),
 ('fresh-no-rotten', [[[1]]], -1),
 ('already-rotten', [[[2, 2]]], 0),
 ('unreachable', [[[2, 0, 1]]], -1),
 ('two-sources', [[[2, 1, 1, 1, 2]]], 2),
 ('classic', [[[2, 1, 1], [1, 1, 0], [0, 1, 1]]], 4),
 ('random1', [[[1], [1], [1], [2], [1], [0]]], 3),
 ('random2',
  [[[1, 1, 1, 1, 1, 1],
    [1, 0, 0, 1, 1, 2],
    [1, 1, 0, 1, 0, 1],
    [1, 1, 1, 0, 2, 0],
    [1, 0, 1, 1, 1, 1],
    [1, 1, 1, 2, 1, 2]]],
  7),
 ('random3',
  [[[0, 0, 1, 2], [1, 1, 1, 1], [1, 1, 1, 2], [1, 2, 1, 1], [0, 1, 1, 1], [1, 0, 1, 1]]],
  -1),
 ('random4',
  [[[1, 1, 0, 1, 1], [1, 1, 1, 1, 1], [2, 0, 2, 1, 1], [1, 2, 1, 2, 0], [0, 1, 1, 0, 1]]],
  -1),
 ('random5', [[[1, 1, 2, 1], [1, 1, 1, 0]]], 3),
 ('random6', [[[0]]], 0),
 ('random7', [[[1, 1, 1, 1], [1, 1, 1, 0], [0, 1, 1, 1], [0, 1, 1, 1]]], -1),
 ('random8', [[[1, 2, 1, 0, 1, 1], [0, 0, 0, 0, 1, 1], [0, 0, 1, 1, 1, 1]]], -1),
 ('random9', [[[1, 1, 1, 2, 1], [1, 1, 2, 1, 2], [2, 1, 1, 1, 1]]], 2),
 ('random10', [[[0, 2, 1], [2, 0, 1], [1, 1, 0], [0, 2, 1], [1, 0, 2], [0, 0, 0]]], -1)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
