"""Autotests for 108. Word Break, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'wordBreak'
SPEC = {}
CASES = [(['neetcode', ['neet', 'code']], True),
 (['applepenapple', ['apple', 'pen', 'ape']], True),
 (['catsincars', ['cats', 'cat', 'sin', 'in', 'car']], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single-word', ['a', ['a']], True),
 ('reuse-word', ['aaaa', ['a']], True),
 ('no-match', ['abc', ['d']], False),
 ('needs-backtrack', ['aaab', ['a', 'aa', 'aab']], True),
 ('classic-no', ['catsandog', ['cats', 'dog', 'sand', 'and', 'cat']], False),
 ('random1', ['bbab', ['aa']], False),
 ('random2', ['aaa', ['bbb', 'bb']], False),
 ('random3', ['baaa', ['baa', 'abb', 'ba', 'a']], True),
 ('random4', ['bbaabbbb', ['ba', 'b', 'a', 'aba']], True),
 ('random5', ['aaaaaab', ['b']], False),
 ('random6', ['aabbaabaaaa', ['bbb', 'bba', 'a']], False),
 ('random7', ['aabbbabaab', ['a']], False),
 ('random8', ['aaab', ['bbb', 'abb', 'a']], False),
 ('random9', ['bbabbaaa', ['ba', 'b', 'a']], True),
 ('random10', ['ab', ['baa']], False)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: ['a' * 150 + 'b', ['a', 'aa', 'aaa', 'aaaa', 'aaaaa', 'aaaaaa']], False),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
