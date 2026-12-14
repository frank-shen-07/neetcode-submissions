"""Autotests for 121. Regular Expression Matching, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'isMatch'
SPEC = {}
CASES = [(['aa', '.b'], False), (['nnn', 'n*'], True), (['xyz', '.*z'], True)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('exact', ['abc', 'abc'], True),
 ('star-zero', ['b', 'a*b'], True),
 ('dot-star', ['anything', '.*'], True),
 ('star-many', ['aaaa', 'a*'], True),
 ('too-short', ['ab', '.*c'], False),
 ('classic', ['aab', 'c*a*b'], True),
 ('classic-no', ['mississippi', 'mis*is*p*.'], False),
 ('dot-not-empty', ['', '.'], False),
 ('empty-star', ['', 'a*b*'], True),
 ('random1', ['aabab', 'a*a*'], False),
 ('random2', ['a', 'bb*b'], False),
 ('random3', ['abba', 'b.'], False),
 ('random4', ['aba', '.ab'], False),
 ('random5', ['baabb', 'b..b.'], True),
 ('random6', ['abaaa', '.*abb'], False),
 ('random7', ['b', '.bab*.'], False),
 ('random8', ['bbbba', '.a.bb'], False),
 ('random9', ['b', '.*ab.'], False),
 ('random10', ['b', 'a'], False)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
