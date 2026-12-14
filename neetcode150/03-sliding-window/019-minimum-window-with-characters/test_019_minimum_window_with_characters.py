"""Autotests for 019. Minimum Window Substring, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'minWindow'
SPEC = {}
CASES = [(['OUZODYXAZV', 'XYZ'], 'YXAZ'), (['xyz', 'xyz'], 'xyz'), (['x', 'xy'], '')]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('same', ['a', 'a'], 'a'),
 ('t-longer', ['a', 'aa'], ''),
 ('missing-char', ['ABC', 'D'], ''),
 ('repeated-t', ['aaflslflsldkalskaaa', 'aaa'], 'aaa'),
 ('case-matters', ['aA', 'A'], 'A'),
 ('whole-string', ['ADOBECODEBANC', 'ADOBECODEBANC'], 'ADOBECODEBANC'),
 ('classic', ['ADOBECODEBANC', 'ABC'], 'BANC'),
 ('needs-two-copies', ['abab', 'aab'], 'aba'),
 ('random1', ['C', 'A'], ''),
 ('random2', ['aBCa', 'CC'], ''),
 ('random3', ['CACa', 'B'], ''),
 ('random4', ['CaaAAaBB', 'aaa'], 'aaAAa'),
 ('random5', ['aAA', 'CAa'], ''),
 ('random6', ['aA', 'a'], 'a'),
 ('random7', ['A', 'aC'], ''),
 ('random8', ['CCaAACBaaC', 'CBa'], 'CBa'),
 ('random9', ['a', 'A'], ''),
 ('random10', ['CB', 'CAC'], '')]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
