"""Autotests for 073. Word Search, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'exist'
SPEC = {}
CASES = [([[['A', 'B', 'C', 'D'], ['S', 'A', 'A', 'T'], ['A', 'C', 'A', 'E']], 'CAT'], True),
 ([[['A', 'B', 'C', 'D'], ['S', 'A', 'A', 'T'], ['A', 'C', 'A', 'E']], 'BAT'], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single-cell-yes', [[['A']], 'A'], True),
 ('single-cell-no', [[['A']], 'B'], False),
 ('reuse-not-allowed', [[['A', 'B']], 'ABA'], False),
 ('too-long', [[['A', 'B'], ['C', 'D']], 'ABDCA'], False),
 ('snake', [[['A', 'B'], ['C', 'D']], 'ABDC'], True),
 ('diagonal-not-allowed', [[['A', 'B'], ['C', 'D']], 'AD'], False),
 ('classic-see', [[['A', 'B', 'C', 'E'], ['S', 'F', 'C', 'S'], ['A', 'D', 'E', 'E']], 'SEE'], True),
 ('classic-abcb',
  [[['A', 'B', 'C', 'E'], ['S', 'F', 'C', 'S'], ['A', 'D', 'E', 'E']], 'ABCB'],
  False),
 ('random1', [[['B'], ['C'], ['C']], 'CCB'], True),
 ('random2', [[['A'], ['B']], 'A'], True),
 ('random3', [[['C', 'A', 'B']], 'AB'], True),
 ('random4', [[['A', 'B', 'B', 'C']], 'BBC'], True),
 ('random5', [[['B', 'B'], ['C', 'C']], 'CC'], True),
 ('random6', [[['A', 'B'], ['B', 'C']], 'BABC'], True),
 ('random7', [[['C', 'A', 'A'], ['B', 'C', 'B'], ['C', 'A', 'A']], 'CACB'], True),
 ('random8', [[['A', 'B', 'A', 'B'], ['B', 'B', 'B', 'A']], 'BB'], True),
 ('random9', [[['C', 'B', 'B']], 'BC'], True),
 ('random10', [[['A'], ['C']], 'C'], True)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
