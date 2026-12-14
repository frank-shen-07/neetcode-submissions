"""Autotests for 010. Valid Palindrome, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, rand_str, run_solution

METHOD = 'isPalindrome'
SPEC = {}
CASES = [(['Was it a car or a cat I saw?'], True), (['tab a cat'], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('empty', [''], True),
 ('only-spaces', ['   '], True),
 ('only-punctuation', ['.,!?'], True),
 ('single-char', ['a'], True),
 ('mixed-case', ['Aa'], True),
 ('digits', ['12321'], True),
 ('digits-not-palindrome', ['0P'], False),
 ('letters-and-digits', ['a1b2b1a'], True),
 ('classic', ['A man, a plan, a canal: Panama'], True),
 ('race-a-car', ['race a car'], False),
 ('random1', ['b,,,,b'], True),
 ('random2', [',BB,'], True),
 ('random3', [' 1A,. ba'], False),
 ('random4', ['1AAAaB,b'], False),
 ('random5', [''], True),
 ('random6', ['BbB'], True),
 ('random7', ['BB AA BB'], True),
 ('random8', ['..'], True),
 ('random9', ['a AbB.'], False),
 ('random10', ['b BBab'], False)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [rand_str(50000, 'ab ,', 10) + rand_str(50000, 'ab ,', 10)[::-1]], True),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
