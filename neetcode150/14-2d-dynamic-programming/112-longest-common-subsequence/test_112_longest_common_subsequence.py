"""Autotests for 112. Longest Common Subsequence, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, rand_str, run_solution

METHOD = 'longestCommonSubsequence'
SPEC = {}
CASES = [(['cat', 'crabt'], 3), (['abcd', 'abcd'], 4), (['abcd', 'efgh'], 0)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single-same', ['a', 'a'], 1),
 ('single-diff', ['a', 'b'], 0),
 ('subsequence', ['abcde', 'ace'], 3),
 ('reversed', ['abc', 'cba'], 1),
 ('repeated', ['aaaa', 'aa'], 2),
 ('random1', ['abcab', 'cc'], 1),
 ('random2', ['abcacc', 'aa'], 2),
 ('random3', ['abac', 'bbcba'], 2),
 ('random4', ['caa', 'babcabacc'], 3),
 ('random5', ['cbbcbbba', 'baacaacab'], 3),
 ('random6', ['cbcaab', 'cacbbccac'], 4),
 ('random7', ['aacb', 'bcbcbccab'], 2),
 ('random8', ['bbacbcbcab', 'abaac'], 3),
 ('random9', ['bbbaca', 'acacb'], 3),
 ('random10', ['caaac', 'ccccbcacb'], 3)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [rand_str(1000, 'abcd', 112), rand_str(1000, 'abcd', 1120)], 645),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
