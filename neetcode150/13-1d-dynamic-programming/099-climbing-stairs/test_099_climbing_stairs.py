"""Autotests for 099. Climbing Stairs, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'climbStairs'
SPEC = {}
CASES = [([2], 2), ([3], 3)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('n-1', [1], 1),
 ('n-4', [4], 5),
 ('n-5', [5], 8),
 ('n-10', [10], 89),
 ('n-20', [20], 10946),
 ('n-30', [30], 1346269),
 ('n-45', [45], 1836311903),
 ('random1', [26], 196418),
 ('random2', [16], 1597),
 ('random3', [43], 701408733),
 ('random4', [44], 1134903170),
 ('random5', [45], 1836311903)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
