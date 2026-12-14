"""Autotests for 018. Permutation in String, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, rand_str, run_solution

METHOD = 'checkInclusion'
SPEC = {}
CASES = [(['abc', 'lecabee'], True), (['abc', 'lecaabee'], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('same-string', ['ab', 'ab'], True),
 ('s1-longer', ['abcd', 'abc'], False),
 ('single-found', ['a', 'bca'], True),
 ('single-missing', ['z', 'abc'], False),
 ('at-end', ['ab', 'eidbaooo'], True),
 ('split-letters', ['ab', 'eidboaoo'], False),
 ('repeated-letters', ['aab', 'abaa'], True),
 ('counts-matter', ['aab', 'abb'], False),
 ('random1', ['cbca', 'acbacacccba'], True),
 ('random2', ['c', 'bccaacbacbac'], True),
 ('random3', ['baaa', 'cbbbba'], False),
 ('random4', ['aab', 'aa'], False),
 ('random5', ['caaa', 'aabaaabca'], False),
 ('random6', ['ba', 'c'], False),
 ('random7', ['cb', 'baacc'], False),
 ('random8', ['acac', 'baaccbbbba'], True),
 ('random9', ['ba', 'acb'], False),
 ('random10', ['bc', 'ccaaabac'], False)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: ['abcdefghij', rand_str(100000, 'abcdefghijklmnopqrstuvwxyz', 18)], False),
    ('large2', lambda: ['zyx', rand_str(100000, 'ab', 19) + 'xzy'], True),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
