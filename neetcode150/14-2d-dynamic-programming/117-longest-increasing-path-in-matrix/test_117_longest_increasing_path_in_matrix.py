"""Autotests for 117. Longest Increasing Path in Matrix, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'longestIncreasingPath'
SPEC = {}
CASES = [([[[5, 5, 3], [2, 3, 6], [1, 1, 1]]], 4), ([[[1, 2, 3], [2, 1, 4], [7, 6, 5]]], 7)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[[1]]], 1),
 ('flat', [[[2, 2], [2, 2]]], 1),
 ('one-row', [[[1, 2, 3, 4]]], 4),
 ('one-column', [[[4], [3], [2], [1]]], 4),
 ('spiral', [[[1, 2, 3], [8, 9, 4], [7, 6, 5]]], 9),
 ('random1', [[[0, 4, 5, 6, 5], [9, 7, 4, 4, 9], [9, 3, 5, 6, 4], [3, 2, 9, 1, 9]]], 4),
 ('random2', [[[9, 1, 6, 4]]], 2),
 ('random3', [[[9, 1, 0, 5], [1, 5, 7, 5], [3, 6, 3, 7], [1, 0, 5, 8], [4, 5, 5, 1]]], 4),
 ('random4', [[[9, 7, 6], [7, 9, 4], [3, 1, 9], [8, 9, 6]]], 4),
 ('random5', [[[0], [2], [9], [8]]], 3),
 ('random6', [[[1, 7, 2, 0]]], 3),
 ('random7',
  [[[6, 7, 4, 4, 6], [1, 6, 2, 7, 0], [7, 8, 3, 2, 9], [3, 1, 2, 3, 1], [0, 0, 6, 5, 4]]],
  6),
 ('random8', [[[6, 0], [9, 1], [5, 9]]], 3),
 ('random9', [[[7], [7], [2], [9], [7]]], 2),
 ('random10', [[[7, 3, 5], [4, 7, 9], [2, 4, 3]]], 4)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [[[(row * 37 + col * 101) % 1000 for col in range(150)] for row in range(150)]], 28),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
