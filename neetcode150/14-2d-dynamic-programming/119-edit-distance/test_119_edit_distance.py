"""Autotests for 119. Edit Distance, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, rand_str, run_solution

METHOD = 'minDistance'
SPEC = {}
CASES = [(['monkeys', 'money'], 2), (['neatcdee', 'neetcode'], 3)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('both-empty', ['', ''], 0),
 ('first-empty', ['', 'abc'], 3),
 ('second-empty', ['abc', ''], 3),
 ('same', ['abc', 'abc'], 0),
 ('one-replace', ['abc', 'abd'], 1),
 ('classic', ['horse', 'ros'], 3),
 ('classic-2', ['intention', 'execution'], 5),
 ('random1', ['', 'cabaabba'], 8),
 ('random2', ['aba', 'cbc'], 2),
 ('random3', ['abab', 'ac'], 3),
 ('random4', ['', 'caaa'], 4),
 ('random5', ['cabac', 'c'], 4),
 ('random6', ['', ''], 0),
 ('random7', ['baabba', 'accacba'], 4),
 ('random8', ['bcbaa', ''], 5),
 ('random9', ['babba', 'b'], 4),
 ('random10', ['bbbaacb', 'aaacbcc'], 5)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [rand_str(500, 'abcde', 119), rand_str(500, 'abcde', 1190)], 291),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
