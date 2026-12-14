"""Autotests for 105. Decode Ways, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'numDecodings'
SPEC = {}
CASES = [(['12'], 2), (['01'], 0)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single-zero', ['0'], 0),
 ('single', ['7'], 1),
 ('ten', ['10'], 1),
 ('twenty-six', ['26'], 2),
 ('twenty-seven', ['27'], 1),
 ('double-zero', ['100'], 0),
 ('thirty', ['30'], 0),
 ('zero-in-middle', ['2101'], 1),
 ('many-ones', ['1111111111'], 89),
 ('random1', ['0'], 0),
 ('random2', ['30016'], 0),
 ('random3', ['6632'], 1),
 ('random4', ['27621710201'], 3),
 ('random5', ['6617602'], 0),
 ('random6', ['12222070'], 0),
 ('random7', ['0022'], 0),
 ('random8', ['2203000606'], 0),
 ('random9', ['7071173227'], 0),
 ('random10', ['63'], 1)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: ['1' * 60], 2504730781961),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
