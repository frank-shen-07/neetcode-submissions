"""Autotests for 118. Distinct Subsequences, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'numDistinct'
SPEC = {}
CASES = [(['caaat', 'cat'], 3), (['xxyxy', 'xy'], 5)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('t-longer', ['a', 'aa'], 0),
 ('equal', ['abc', 'abc'], 1),
 ('no-match', ['abc', 'd'], 0),
 ('all-same', ['aaaa', 'aa'], 6),
 ('classic', ['rabbbit', 'rabbit'], 3),
 ('classic-2', ['babgbag', 'bag'], 5),
 ('random1', ['aaaa', 'aa'], 6),
 ('random2', ['bbabb', 'bb'], 6),
 ('random3', ['bbbaaaa', 'b'], 3),
 ('random4', ['bbbbbbaa', 'a'], 2),
 ('random5', ['babba', 'aaa'], 0),
 ('random6', ['abbbaaa', 'bbb'], 1),
 ('random7', ['bbbba', 'abbb'], 0),
 ('random8', ['bbbabbabba', 'ab'], 6),
 ('random9', ['aaabab', 'bab'], 1),
 ('random10', ['aaaaaab', 'abba'], 0)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: ['a' * 1000, 'a' * 5], 8250291250200),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
