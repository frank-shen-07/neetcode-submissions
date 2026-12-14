"""Autotests for 025. Car Fleet, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'carFleet'
SPEC = {}
CASES = [([10, [1, 4], [3, 2]], 1), ([10, [4, 1, 0, 7], [2, 2, 1, 1]], 3)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single-car', [10, [3], [3]], 1),
 ('catch-at-target', [10, [0, 5], [2, 1]], 1),
 ('never-catch', [10, [0, 5], [1, 2]], 2),
 ('all-same-speed', [20, [1, 5, 9], [2, 2, 2]], 3),
 ('one-big-fleet', [100, [0, 2, 4], [4, 2, 1]], 1),
 ('classic', [12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]], 3),
 ('start-at-zero', [1, [0], [1]], 1),
 ('random1', [8, [0], [2]], 1),
 ('random2', [13, [10, 12, 3, 6], [6, 3, 4, 3]], 4),
 ('random3', [6, [2, 0, 4, 1, 3, 5], [6, 1, 1, 5, 1, 5]], 4),
 ('random4', [10, [0], [3]], 1),
 ('random5', [7, [6, 2, 3, 5, 4, 0], [6, 6, 3, 6, 6, 1]], 5),
 ('random6', [7, [4, 0, 3, 2], [1, 1, 6, 2]], 2),
 ('random7', [25, [10, 9, 19, 8, 7, 20], [6, 3, 5, 1, 2, 3]], 4),
 ('random8', [18, [7, 0, 9, 1], [2, 2, 6, 4]], 3),
 ('random9', [24, [19, 1, 15, 14, 10, 6, 11, 4], [4, 5, 4, 4, 6, 4, 3, 1]], 6),
 ('random10', [19, [13, 0], [3, 6]], 2)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
