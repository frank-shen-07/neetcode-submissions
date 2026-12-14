"""Autotests for 002. Valid Anagram, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, rand_str, run_solution

METHOD = 'isAnagram'
SPEC = {}
CASES = [(['racecar', 'carrace'], True), (['jar', 'jam'], False), (['x', 'x'], True)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('both-empty', ['', ''], True),
 ('diff-length', ['a', 'ab'], False),
 ('same-letters-diff-counts', ['aab', 'abb'], False),
 ('identical', ['abc', 'abc'], True),
 ('single-diff', ['a', 'b'], False),
 ('repeated', ['aaaa', 'aaaa'], True),
 ('one-empty', ['', 'a'], False),
 ('long-anagram', ['anagramnagaram', 'nagaramanagram'], True),
 ('random1', ['cbaaabba', 'acbcaaaab'], False),
 ('random2', ['', 'acabbccbac'], False),
 ('random3', ['ccbcbcaab', 'abbcacbaba'], False),
 ('random4', ['caaaabab', 'aacbabaa'], True),
 ('random5', ['a', 'a'], True),
 ('random6', ['bbc', 'bbc'], True),
 ('random7', ['cacbaa', 'acbcaa'], True),
 ('random8', ['', ''], True),
 ('random9', ['babaccac', 'cbaaacbbbc'], False),
 ('random10', ['ccbc', 'cab'], False)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [rand_str(50000, 'abcdefghijklmnopqrstuvwxyz', 2), rand_str(50000, 'abcdefghijklmnopqrstuvwxyz', 2)[::-1]], True),
    ('large2', lambda: [rand_str(50000, 'ab', 3), rand_str(50000, 'ab', 4)], False),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
