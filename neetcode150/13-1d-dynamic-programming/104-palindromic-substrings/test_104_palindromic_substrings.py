"""Autotests for 104. Palindromic Substrings, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'countSubstrings'
SPEC = {}
CASES = [(['abc'], 3), (['aaa'], 6)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', ['a'], 1),
 ('two-same', ['aa'], 3),
 ('two-diff', ['ab'], 2),
 ('all-same', ['aaaaa'], 15),
 ('mixed', ['abba'], 6),
 ('random1', ['bbabb'], 9),
 ('random2', ['bb'], 3),
 ('random3', ['bbaaabbaab'], 21),
 ('random4', ['b'], 1),
 ('random5', ['bbbab'], 9),
 ('random6', ['aaaba'], 9),
 ('random7', ['aa'], 3),
 ('random8', ['aaaa'], 10),
 ('random9', ['bab'], 4),
 ('random10', ['abbbaababaaab'], 28)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: ['a' * 1000], 500500),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
