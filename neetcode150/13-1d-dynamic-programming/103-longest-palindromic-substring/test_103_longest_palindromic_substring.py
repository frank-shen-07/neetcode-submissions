"""Autotests for 103. Longest Palindromic Substring, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution.

Any longest palindromic substring is accepted.
"""
import pytest

from nc_support import load_solution, rand_str, run_solution

METHOD = 'longestPalindrome'
SPEC = {'special': 'any_longest_palindrome'}
CASES = [(['ababd'], 'bab'), (['abbc'], 'bb')]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', ['a'], 'a'),
 ('all-same', ['aaaa'], 'aaaa'),
 ('no-repeat', ['abcd'], 'a'),
 ('even', ['cbbd'], 'bb'),
 ('whole', ['racecar'], 'racecar'),
 ('digits', ['1221'], '1221'),
 ('at-end', ['abcdcbe'], 'bcdcb'),
 ('random1', ['bbaaaaa'], 'aaaaa'),
 ('random2', ['bbababa'], 'babab'),
 ('random3', ['bbaabb'], 'bbaabb'),
 ('random4', ['abaabbaa'], 'aabbaa'),
 ('random5', ['aaabbbaabbabaa'], 'aabbbaa'),
 ('random6', ['bbabbbbbaabaaa'], 'abbbbba'),
 ('random7', ['ba'], 'b'),
 ('random8', ['babaaaba'], 'abaaaba'),
 ('random9', ['aaaabbbbbba'], 'abbbbbba'),
 ('random10', ['abbb'], 'bbb')]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [rand_str(1000, 'abcdefghijklmnopqrstuvwxyz', 103)], 'rtr'),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
