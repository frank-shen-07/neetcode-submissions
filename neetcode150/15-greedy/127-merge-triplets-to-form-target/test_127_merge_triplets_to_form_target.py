"""Autotests for 127. Merge Triplets to Form Target, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'mergeTriplets'
SPEC = {}
CASES = [([[[1, 2, 3], [7, 1, 1]], [7, 2, 3]], True),
 ([[[2, 5, 6], [1, 4, 4], [5, 7, 5]], [5, 4, 6]], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single-exact', [[[1, 2, 3]], [1, 2, 3]], True),
 ('single-wrong', [[[1, 2, 3]], [1, 2, 4]], False),
 ('too-big-part', [[[3, 4, 5], [4, 5, 6]], [3, 2, 5]], False),
 ('needs-two', [[[2, 5, 3], [1, 8, 4], [1, 7, 5]], [2, 7, 5]], True),
 ('classic', [[[2, 5, 3], [2, 3, 4], [1, 2, 5], [5, 2, 3]], [5, 5, 5]], True),
 ('random1', [[[2, 3, 1], [2, 4, 5], [5, 5, 2], [6, 2, 1]], [5, 4, 2]], False),
 ('random2', [[[1, 4, 5], [2, 5, 5], [3, 2, 5], [2, 3, 4]], [1, 3, 4]], False),
 ('random3', [[[6, 4, 3], [3, 6, 3], [4, 5, 6]], [1, 5, 5]], False),
 ('random4', [[[1, 3, 4], [6, 6, 2], [1, 2, 1], [3, 3, 6], [3, 1, 3]], [5, 6, 6]], False),
 ('random5', [[[1, 5, 4], [3, 5, 3], [5, 2, 4], [2, 6, 2], [5, 6, 2]], [2, 3, 1]], False),
 ('random6',
  [[[1, 6, 3], [4, 5, 1], [5, 1, 4], [2, 2, 2], [4, 3, 1], [5, 6, 3]], [6, 5, 6]],
  False),
 ('random7',
  [[[6, 3, 1], [5, 4, 2], [4, 2, 3], [5, 1, 6], [3, 2, 2], [6, 4, 6]], [2, 5, 6]],
  False),
 ('random8', [[[5, 6, 4]], [1, 1, 5]], False),
 ('random9', [[[1, 4, 6], [4, 5, 5], [1, 4, 1]], [6, 1, 3]], False),
 ('random10', [[[4, 1, 3], [3, 1, 3], [5, 3, 4], [6, 3, 6]], [3, 6, 1]], False)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
