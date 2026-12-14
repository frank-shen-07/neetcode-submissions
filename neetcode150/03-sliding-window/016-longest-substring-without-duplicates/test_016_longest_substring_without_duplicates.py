"""Autotests for 016. Longest Substring Without Repeating Characters, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, rand_str, run_solution

METHOD = 'lengthOfLongestSubstring'
SPEC = {}
CASES = [(['zxyzxyz'], 3), (['xxxx'], 1)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('empty', [''], 0),
 ('single', ['a'], 1),
 ('all-unique', ['abcdef'], 6),
 ('space', [' '], 1),
 ('spaces-and-symbols', ['a b!c a'], 5),
 ('abba', ['abba'], 2),
 ('pwwkew', ['pwwkew'], 3),
 ('digits', ['1231234'], 4),
 ('repeat-at-end', ['abcdd'], 4),
 ('random1', ['d c bacdad '], 5),
 ('random2', ['  d b dba ccccc'], 5),
 ('random3', ['ccb ccadbb'], 4),
 ('random4', ['c ccc b'], 3),
 ('random5', ['ccdab d b'], 5),
 ('random6', ['bc ca'], 3),
 ('random7', ['cd'], 2),
 ('random8', [' ddbbbdbdad'], 3),
 ('random9', ['bdaad d'], 3),
 ('random10', ['cadcddbabd bcbc'], 4)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [rand_str(50000, 'abcdefghijklmnopqrstuvwxyz', 16)], 20),
    ('large2', lambda: [''.join(chr(33 + i % 90) for i in range(50000))], 90),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
