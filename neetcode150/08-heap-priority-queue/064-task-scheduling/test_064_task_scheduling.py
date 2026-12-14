"""Autotests for 064. Task Scheduler, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, rand_ints, run_solution

METHOD = 'leastInterval'
SPEC = {}
CASES = [([['X', 'X', 'Y', 'Y'], 2], 5), ([['A', 'A', 'A', 'B', 'C'], 3], 9)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('n-zero', [['A', 'A', 'B'], 0], 3),
 ('single', [['A'], 5], 1),
 ('one-type', [['A', 'A', 'A'], 2], 7),
 ('many-types', [['A', 'B', 'C', 'D', 'E', 'A'], 2], 6),
 ('tie-for-most', [['A', 'A', 'A', 'B', 'B', 'B'], 2], 8),
 ('no-idle-needed', [['A', 'A', 'B', 'B', 'C', 'C', 'D', 'D'], 1], 8),
 ('random1', [['A', 'C', 'B', 'D'], 0], 4),
 ('random2', [['B', 'A', 'C'], 2], 3),
 ('random3', [['C', 'B', 'D', 'A', 'B', 'B', 'C', 'C'], 4], 12),
 ('random4', [['B', 'A', 'D', 'C', 'D', 'A', 'B', 'A'], 4], 11),
 ('random5', [['D', 'B', 'C'], 4], 3),
 ('random6', [['D', 'A', 'B'], 0], 3),
 ('random7', [['B', 'D', 'C', 'D', 'C', 'D', 'D', 'D', 'B', 'D', 'A'], 0], 11),
 ('random8', [['A', 'A', 'D', 'A', 'A', 'D', 'C', 'B', 'A', 'C', 'B'], 4], 21),
 ('random9', [['A', 'B', 'C', 'C', 'A', 'C', 'B'], 2], 7),
 ('random10', [['D', 'A', 'A', 'C', 'B', 'D', 'C', 'B'], 2], 8)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [[chr(65 + x) for x in rand_ints(10000, 0, 25, 64)], 50], 21931),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
