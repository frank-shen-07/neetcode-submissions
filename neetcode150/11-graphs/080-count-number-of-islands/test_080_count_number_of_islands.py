"""Autotests for 080. Number of Islands, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, rand_ints, run_solution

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


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single-land', [[['1']]], 1),
 ('single-water', [[['0']]], 0),
 ('all-land', [[['1', '1', '1', '1'], ['1', '1', '1', '1'], ['1', '1', '1', '1']]], 1),
 ('diagonal-not-connected', [[['1', '0'], ['0', '1']]], 2),
 ('checkerboard', [[['1', '0', '1'], ['0', '1', '0'], ['1', '0', '1']]], 5),
 ('one-row', [[['1', '0', '1', '1', '0', '1']]], 3),
 ('one-column', [[['1'], ['1'], ['0'], ['1']]], 2),
 ('ring', [[['1', '1', '1'], ['1', '0', '1'], ['1', '1', '1']]], 1),
 ('random1',
  [[['1', '0', '0', '0', '0'],
    ['0', '0', '1', '0', '0'],
    ['1', '0', '0', '1', '1'],
    ['0', '1', '1', '1', '1']]],
  4),
 ('random2',
  [[['1', '0', '1', '1', '1'],
    ['1', '0', '0', '0', '0'],
    ['1', '0', '0', '1', '1'],
    ['1', '1', '1', '1', '0'],
    ['0', '1', '0', '1', '0']]],
  2),
 ('random3', [[['0']]], 0),
 ('random4',
  [[['1', '1', '1', '0', '0'],
    ['1', '1', '1', '1', '1'],
    ['1', '1', '0', '0', '0'],
    ['0', '1', '0', '1', '0']]],
  2),
 ('random5', [[['1'], ['0']]], 1),
 ('random6', [[['1']]], 1),
 ('random7', [[['0', '0'], ['0', '0'], ['0', '1'], ['0', '1'], ['1', '0'], ['1', '0']]], 2),
 ('random8', [[['1', '0', '1', '1', '0']]], 2),
 ('random9', [[['0', '0', '1', '0', '0']]], 1),
 ('random10', [[['1', '1', '0']]], 1)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [[['1' if v else '0' for v in rand_ints(300, 0, 1, 80 + row)] for row in range(300)]], 5969),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
