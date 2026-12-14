"""Autotests for 046. Maximum Depth of Binary Tree, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'maxDepth'
SPEC = {'args': {'0': 'tree'}}
CASES = [([[1, 2, 3, None, None, 4]], 3), ([[]], 0)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[1]], 1),
 ('left-chain', [[1, 2, None, 3, None, 4, None, 5, None, 6]], 6),
 ('right-chain', [[1, None, 2, None, 3, None, 4, None, 5, None, 6]], 6),
 ('full', [[1, 2, 3, 4, 5, 6, 7]], 3),
 ('zigzag', [[1, 2, None, None, 3, 4]], 4),
 ('random1',
  [[9,
    1,
    5,
    None,
    1,
    -8,
    -6,
    None,
    -2,
    -4,
    -9,
    -4,
    None,
    None,
    None,
    -5,
    None,
    10,
    None,
    None,
    None,
    -2,
    None,
    None,
    -8]],
  6),
 ('random2', [[-6, 1, 6, None, None, -9, -7, 1, None, -10]], 4),
 ('random3', [[-5, 7, -7, None, 4]], 3),
 ('random4', [[-4, 2]], 2),
 ('random5', [[]], 0),
 ('random6',
  [[5, 6, -8, None, 4, 4, 0, -10, None, -1, None, None, None, -4, None, 4, -10, -10]],
  6),
 ('random7', [[-7, 3, -5, -5, -1, None, -7, None, 3, -7, None, None, 9]], 4),
 ('random8', [[3, 9]], 2),
 ('random9', [[1, -5, 0, 6, 0, None, None, None, None, None, -5, None, -1, 5]], 6),
 ('random10', [[-4, None, -4, None, -7]], 3)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [[i for i in range(1, 4096)]], 12),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
