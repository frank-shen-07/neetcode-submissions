"""Autotests for 081. Max Area of Island, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'maxAreaOfIsland'
SPEC = {}
CASES = [([[[0, 1, 1, 0, 1], [1, 0, 1, 0, 1], [0, 1, 1, 0, 1], [0, 1, 0, 0, 1]]], 6)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single-land', [[[1]]], 1),
 ('all-water', [[[0, 0], [0, 0]]], 0),
 ('all-land', [[[1, 1, 1], [1, 1, 1]]], 6),
 ('diagonal-not-connected', [[[1, 0], [0, 1]]], 1),
 ('one-row', [[[1, 1, 0, 1]]], 2),
 ('random1', [[[1, 1, 1], [0, 1, 0], [0, 0, 1], [1, 1, 0]]], 4),
 ('random2', [[[1, 0], [0, 1], [1, 0], [0, 1], [0, 0]]], 1),
 ('random3', [[[1]]], 1),
 ('random4', [[[0, 0, 1]]], 1),
 ('random5',
  [[[1, 0, 1, 1, 0, 1],
    [0, 0, 0, 0, 1, 0],
    [0, 1, 0, 1, 0, 1],
    [1, 1, 1, 0, 1, 1],
    [0, 0, 1, 1, 0, 1]]],
  6),
 ('random6',
  [[[1, 1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 1], [0, 1, 0, 1], [0, 1, 1, 1], [1, 0, 0, 0]]],
  7),
 ('random7', [[[0, 0], [0, 0], [1, 1], [1, 1], [0, 0]]], 4),
 ('random8', [[[1, 0, 0], [0, 0, 0], [0, 1, 0], [1, 1, 1], [0, 1, 0]]], 5),
 ('random9', [[[0, 1, 0]]], 1),
 ('random10', [[[0, 0, 1], [0, 1, 1], [0, 0, 1], [1, 0, 1], [0, 0, 1]]], 6)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
