"""Autotests for 103. Longest Palindromic Substring, built from the examples on the NeetCode problem page.

Any longest palindromic substring is accepted.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'longestPalindrome'
SPEC = {'special': 'any_longest_palindrome'}
CASES = [(['ababd'], 'bab'), (['abbc'], 'bb')]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
