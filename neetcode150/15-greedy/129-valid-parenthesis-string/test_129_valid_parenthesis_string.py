"""Autotests for 129. Valid Parenthesis String, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'checkValidString'
SPEC = {}
CASES = [(['((**)'], True), (['(((*)'], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single-star', ['*'], True),
 ('single-open', ['('], False),
 ('star-pair', ['(*)'], True),
 ('star-as-close', ['(*'], True),
 ('star-too-early', ['*('], False),
 ('stars-only', ['***'], True),
 ('classic', ['(*))'], True),
 ('random1', [')(**(()*'], False),
 ('random2', ['*()'], True),
 ('random3', ['*(('], False),
 ('random4', ['**())*('], False),
 ('random5', [')(*)(*'], False),
 ('random6', [')'], False),
 ('random7', ['(()'], False),
 ('random8', ['((('], False),
 ('random9', ['('], False),
 ('random10', [')*())((*'], False)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
