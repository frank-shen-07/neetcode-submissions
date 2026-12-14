"""Autotests for 017. Longest Repeating Character Replacement, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, rand_str, run_solution

METHOD = 'characterReplacement'
SPEC = {}
CASES = [(['XYYX', 2], 4), (['AAABABB', 1], 5)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', ['A', 0], 1),
 ('k-zero', ['AABBB', 0], 3),
 ('k-covers-all', ['ABCD', 4], 4),
 ('all-same', ['AAAA', 2], 4),
 ('k-zero-alternating', ['ABAB', 0], 1),
 ('k-one', ['ABAB', 1], 3),
 ('big-k', ['ABCDE', 10], 5),
 ('random1', ['CBAABBAB', 2], 5),
 ('random2', ['C', 2], 1),
 ('random3', ['CCBCBCBB', 4], 8),
 ('random4', ['CBABACBBBACA', 1], 4),
 ('random5', ['ABACAABB', 3], 7),
 ('random6', ['AACBB', 0], 2),
 ('random7', ['CCACACABBCB', 3], 7),
 ('random8', ['AAAABBC', 3], 7),
 ('random9', ['CBC', 0], 1),
 ('random10', ['C', 1], 1)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [rand_str(100000, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 17), 1000], 1070),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
