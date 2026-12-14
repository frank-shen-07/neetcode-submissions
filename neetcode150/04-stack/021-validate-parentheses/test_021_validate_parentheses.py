"""Autotests for 021. Valid Parentheses, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'isValid'
SPEC = {}
CASES = [(['[]'], True), (['([{}])'], True), (['[(])'], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single-open', ['('], False),
 ('single-close', [')'], False),
 ('wrong-order', [')('], False),
 ('nested', ['{[()]}'], True),
 ('adjacent', ['()[]{}'], True),
 ('mismatch', ['(]'], False),
 ('unclosed', ['(()'], False),
 ('extra-close', ['())'], False),
 ('deep', ['(((((((())))))))'], True),
 ('random1', ['{)[{'], False),
 ('random2', ['{]}][((]'], False),
 ('random3', [')]}}{('], False),
 ('random4', ['}(){]['], False),
 ('random5', ['()[[]]]]'], False),
 ('random6', ['()'], True),
 ('random7', ['{{(({[[['], False),
 ('random8', [')}}]'], False),
 ('random9', ['(]]{({]{'], False),
 ('random10', ['}((([]'], False)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: ['(' * 5000 + '[' * 5000 + ']' * 5000 + ')' * 5000], True),
    ('large2', lambda: ['({[]})' * 3000 + ']'], False),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
