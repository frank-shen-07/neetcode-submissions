"""Autotests for 065. Design Twitter, built from the examples on the NeetCode problem page."""
from nc_support import load_solution, run_design

OPS = ['Twitter', 'postTweet', 'postTweet', 'getNewsFeed', 'getNewsFeed', 'follow', 'getNewsFeed', 'getNewsFeed', 'unfollow', 'getNewsFeed']
ARGS = [[], [1, 10], [2, 20], [1], [2], [1, 2], [1], [2], [1, 2], [1]]
EXPECTED = [None, None, None, [10], [20], None, [20, 10], [20], None, [10]]


def test_example1():
    run_design(load_solution(__file__), 'Twitter', OPS, ARGS, EXPECTED, {})
