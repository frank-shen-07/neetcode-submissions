# NeetCode 150 practice set

Every NeetCode 150 problem, one folder each, grouped by category:

- `question.png`: screenshot of the problem statement from neetcode.io
- `solution.py`: the Python starter code from the site, ready for your answer
- `test_NNN_*.py`: autotests: the examples from the problem page, plus edge cases, random
  inputs (made once with a fixed seed) and, for many problems, a few large inputs. Every
  expected answer was checked against a reference solution, and against a brute-force
  solution where one is practical.

Your NeetCode-synced submissions in `Data Structures & Algorithms/` are untouched.

## Running the tests

Nothing to install. The folder carries its own copy of pytest in `_vendor/`, so it works on
any Mac, Linux or Windows computer that has Python 3.9 or newer (the `python3` that comes with
macOS is fine). From inside `neetcode150`:

```bash
./test.sh                                            # everything
./test.sh 01-arrays-hashing                          # one category
./test.sh 01-arrays-hashing/001-duplicate-integer    # one problem
./test.sh -m "not large"                             # skip the big performance inputs
```

`./test.sh` is a shortcut for `python3 run_tests.py`, which takes the same arguments and also
works from the repository root (`python3 neetcode150/run_tests.py`). On Windows use `test.bat`
the same way. Anything after the command goes straight to pytest.

Every test fails until you fill in `solution.py` (a few empty-answer examples pass by chance).
Problems that accept answers in any order, or any valid answer, are compared that way. Linked
lists, trees and graphs are built from the example inputs for you by `nc_support.py`.

On Python 3.9, `Counter` objects that differ only by keys counted 0 are not equal (3.10 and
later ignore those keys), so remove zero counts before comparing if you use that trick.

## Optional: a venv

If you would rather have pytest in a virtual environment, `./setup.sh` (or `setup.bat` on
Windows) builds one in `neetcode150/.venv`. It stays out of git, because a venv only works on
the computer that built it. After that, `source .venv/bin/activate` and plain `pytest` works,
from this folder or from the repository root (`pytest neetcode150`).

## Trying a solution by hand

`solution.py` only defines the `Solution` class, so running it on its own prints nothing. To try
your own input, add a few lines at the bottom:

```python
if __name__ == "__main__":
    print(Solution().hasDuplicate([1, 2, 3, 3]))
```

Then run it from inside `neetcode150`. `PYTHONPATH=.` lets linked list, tree and graph problems
find `nc_support.py` (and its helpers such as `build_list` and `build_tree`):

```bash
PYTHONPATH=. python3 01-arrays-hashing/001-duplicate-integer/solution.py
# Windows (PowerShell): $env:PYTHONPATH="."; py 01-arrays-hashing\001-duplicate-integer\solution.py
```

## Updating the bundled pytest

`_vendor/` holds pytest 8.4.2 and the pure-Python packages it needs (iniconfig, packaging,
pluggy, pygments, plus colorama, exceptiongroup, tomli and typing_extensions for Windows and
Python 3.9 and 3.10). To refresh it, install with the oldest Python you want to support:

```bash
rm -rf _vendor && python3.9 -m pip install --target _vendor --no-compile --only-binary=:all: "pytest==8.4.2" "colorama>=0.4.6" && rm -rf _vendor/bin
```

## Problems

Solved = a submission already exists in `Data Structures & Algorithms/` (21 of 150).

| # | Problem | Category | Difficulty | Files | Solved |
|---|---|---|---|---|---|
| 001 | [Contains Duplicate](https://neetcode.io/problems/duplicate-integer/question) | Arrays & Hashing | Easy | [folder](01-arrays-hashing/001-duplicate-integer) | ✅ |
| 002 | [Valid Anagram](https://neetcode.io/problems/is-anagram/question) | Arrays & Hashing | Easy | [folder](01-arrays-hashing/002-is-anagram) | ✅ |
| 003 | [Two Sum](https://neetcode.io/problems/two-integer-sum/question) | Arrays & Hashing | Easy | [folder](01-arrays-hashing/003-two-integer-sum) | ✅ |
| 004 | [Group Anagrams](https://neetcode.io/problems/anagram-groups/question) | Arrays & Hashing | Medium | [folder](01-arrays-hashing/004-anagram-groups) |  |
| 005 | [Top K Frequent Elements](https://neetcode.io/problems/top-k-elements-in-list/question) | Arrays & Hashing | Medium | [folder](01-arrays-hashing/005-top-k-elements-in-list) |  |
| 006 | [Encode and Decode Strings](https://neetcode.io/problems/string-encode-and-decode/question) | Arrays & Hashing | Medium | [folder](01-arrays-hashing/006-string-encode-and-decode) |  |
| 007 | [Products of Array Except Self](https://neetcode.io/problems/products-of-array-discluding-self/question) | Arrays & Hashing | Medium | [folder](01-arrays-hashing/007-products-of-array-discluding-self) |  |
| 008 | [Valid Sudoku](https://neetcode.io/problems/valid-sudoku/question) | Arrays & Hashing | Medium | [folder](01-arrays-hashing/008-valid-sudoku) |  |
| 009 | [Longest Consecutive Sequence](https://neetcode.io/problems/longest-consecutive-sequence/question) | Arrays & Hashing | Medium | [folder](01-arrays-hashing/009-longest-consecutive-sequence) |  |
| 010 | [Valid Palindrome](https://neetcode.io/problems/is-palindrome/question) | Two Pointers | Easy | [folder](02-two-pointers/010-is-palindrome) | ✅ |
| 011 | [Two Integer Sum II](https://neetcode.io/problems/two-integer-sum-ii/question) | Two Pointers | Medium | [folder](02-two-pointers/011-two-integer-sum-ii) | ✅ |
| 012 | [3Sum](https://neetcode.io/problems/three-integer-sum/question) | Two Pointers | Medium | [folder](02-two-pointers/012-three-integer-sum) |  |
| 013 | [Container With Most Water](https://neetcode.io/problems/max-water-container/question) | Two Pointers | Medium | [folder](02-two-pointers/013-max-water-container) | ✅ |
| 014 | [Trapping Rain Water](https://neetcode.io/problems/trapping-rain-water/question) | Two Pointers | Hard | [folder](02-two-pointers/014-trapping-rain-water) | ✅ |
| 015 | [Best Time to Buy and Sell Stock](https://neetcode.io/problems/buy-and-sell-crypto/question) | Sliding Window | Easy | [folder](03-sliding-window/015-buy-and-sell-crypto) | ✅ |
| 016 | [Longest Substring Without Repeating Characters](https://neetcode.io/problems/longest-substring-without-duplicates/question) | Sliding Window | Medium | [folder](03-sliding-window/016-longest-substring-without-duplicates) | ✅ |
| 017 | [Longest Repeating Character Replacement](https://neetcode.io/problems/longest-repeating-substring-with-replacement/question) | Sliding Window | Medium | [folder](03-sliding-window/017-longest-repeating-substring-with-replacement) |  |
| 018 | [Permutation in String](https://neetcode.io/problems/permutation-string/question) | Sliding Window | Medium | [folder](03-sliding-window/018-permutation-string) |  |
| 019 | [Minimum Window Substring](https://neetcode.io/problems/minimum-window-with-characters/question) | Sliding Window | Hard | [folder](03-sliding-window/019-minimum-window-with-characters) |  |
| 020 | [Sliding Window Maximum](https://neetcode.io/problems/sliding-window-maximum/question) | Sliding Window | Hard | [folder](03-sliding-window/020-sliding-window-maximum) |  |
| 021 | [Valid Parentheses](https://neetcode.io/problems/validate-parentheses/question) | Stack | Easy | [folder](04-stack/021-validate-parentheses) |  |
| 022 | [Min Stack](https://neetcode.io/problems/minimum-stack/question) | Stack | Medium | [folder](04-stack/022-minimum-stack) |  |
| 023 | [Evaluate Reverse Polish Notation](https://neetcode.io/problems/evaluate-reverse-polish-notation/question) | Stack | Medium | [folder](04-stack/023-evaluate-reverse-polish-notation) |  |
| 024 | [Daily Temperatures](https://neetcode.io/problems/daily-temperatures/question) | Stack | Medium | [folder](04-stack/024-daily-temperatures) |  |
| 025 | [Car Fleet](https://neetcode.io/problems/car-fleet/question) | Stack | Medium | [folder](04-stack/025-car-fleet) |  |
| 026 | [Largest Rectangle In Histogram](https://neetcode.io/problems/largest-rectangle-in-histogram/question) | Stack | Hard | [folder](04-stack/026-largest-rectangle-in-histogram) |  |
| 027 | [Binary Search](https://neetcode.io/problems/binary-search/question) | Binary Search | Easy | [folder](05-binary-search/027-binary-search) | ✅ |
| 028 | [Search a 2D Matrix](https://neetcode.io/problems/search-2d-matrix/question) | Binary Search | Medium | [folder](05-binary-search/028-search-2d-matrix) | ✅ |
| 029 | [Koko Eating Bananas](https://neetcode.io/problems/eating-bananas/question) | Binary Search | Medium | [folder](05-binary-search/029-eating-bananas) | ✅ |
| 030 | [Find Minimum in Rotated Sorted Array](https://neetcode.io/problems/find-minimum-in-rotated-sorted-array/question) | Binary Search | Medium | [folder](05-binary-search/030-find-minimum-in-rotated-sorted-array) |  |
| 031 | [Search in Rotated Sorted Array](https://neetcode.io/problems/find-target-in-rotated-sorted-array/question) | Binary Search | Medium | [folder](05-binary-search/031-find-target-in-rotated-sorted-array) |  |
| 032 | [Time Based Key-Value Store](https://neetcode.io/problems/time-based-key-value-store/question) | Binary Search | Medium | [folder](05-binary-search/032-time-based-key-value-store) |  |
| 033 | [Median of Two Sorted Arrays](https://neetcode.io/problems/median-of-two-sorted-arrays/question) | Binary Search | Hard | [folder](05-binary-search/033-median-of-two-sorted-arrays) |  |
| 034 | [Reverse Linked List](https://neetcode.io/problems/reverse-a-linked-list/question) | Linked List | Easy | [folder](06-linked-list/034-reverse-a-linked-list) |  |
| 035 | [Merge Two Sorted Linked Lists](https://neetcode.io/problems/merge-two-sorted-linked-lists/question) | Linked List | Easy | [folder](06-linked-list/035-merge-two-sorted-linked-lists) |  |
| 036 | [Linked List Cycle Detection](https://neetcode.io/problems/linked-list-cycle-detection/question) | Linked List | Easy | [folder](06-linked-list/036-linked-list-cycle-detection) |  |
| 037 | [Reorder Linked List](https://neetcode.io/problems/reorder-linked-list/question) | Linked List | Medium | [folder](06-linked-list/037-reorder-linked-list) |  |
| 038 | [Remove Nth Node From End of List](https://neetcode.io/problems/remove-node-from-end-of-linked-list/question) | Linked List | Medium | [folder](06-linked-list/038-remove-node-from-end-of-linked-list) |  |
| 039 | [Copy Linked List with Random Pointer](https://neetcode.io/problems/copy-linked-list-with-random-pointer/question) | Linked List | Medium | [folder](06-linked-list/039-copy-linked-list-with-random-pointer) |  |
| 040 | [Add Two Numbers](https://neetcode.io/problems/add-two-numbers/question) | Linked List | Medium | [folder](06-linked-list/040-add-two-numbers) |  |
| 041 | [Find the Duplicate Number](https://neetcode.io/problems/find-duplicate-integer/question) | Linked List | Medium | [folder](06-linked-list/041-find-duplicate-integer) |  |
| 042 | [LRU Cache](https://neetcode.io/problems/lru-cache/question) | Linked List | Medium | [folder](06-linked-list/042-lru-cache) |  |
| 043 | [Merge K Sorted Linked Lists](https://neetcode.io/problems/merge-k-sorted-linked-lists/question) | Linked List | Hard | [folder](06-linked-list/043-merge-k-sorted-linked-lists) |  |
| 044 | [Reverse Nodes in K-Group](https://neetcode.io/problems/reverse-nodes-in-k-group/question) | Linked List | Hard | [folder](06-linked-list/044-reverse-nodes-in-k-group) |  |
| 045 | [Invert Binary Tree](https://neetcode.io/problems/invert-a-binary-tree/question) | Trees | Easy | [folder](07-trees/045-invert-a-binary-tree) |  |
| 046 | [Maximum Depth of Binary Tree](https://neetcode.io/problems/depth-of-binary-tree/question) | Trees | Easy | [folder](07-trees/046-depth-of-binary-tree) |  |
| 047 | [Diameter of Binary Tree](https://neetcode.io/problems/binary-tree-diameter/question) | Trees | Easy | [folder](07-trees/047-binary-tree-diameter) |  |
| 048 | [Balanced Binary Tree](https://neetcode.io/problems/balanced-binary-tree/question) | Trees | Easy | [folder](07-trees/048-balanced-binary-tree) | ✅ |
| 049 | [Same Binary Tree](https://neetcode.io/problems/same-binary-tree/question) | Trees | Easy | [folder](07-trees/049-same-binary-tree) |  |
| 050 | [Subtree of Another Tree](https://neetcode.io/problems/subtree-of-a-binary-tree/question) | Trees | Easy | [folder](07-trees/050-subtree-of-a-binary-tree) |  |
| 051 | [Lowest Common Ancestor in Binary Search Tree](https://neetcode.io/problems/lowest-common-ancestor-in-binary-search-tree/question) | Trees | Medium | [folder](07-trees/051-lowest-common-ancestor-in-binary-search-tree) |  |
| 052 | [Binary Tree Level Order Traversal](https://neetcode.io/problems/level-order-traversal-of-binary-tree/question) | Trees | Medium | [folder](07-trees/052-level-order-traversal-of-binary-tree) |  |
| 053 | [Binary Tree Right Side View](https://neetcode.io/problems/binary-tree-right-side-view/question) | Trees | Medium | [folder](07-trees/053-binary-tree-right-side-view) |  |
| 054 | [Count Good Nodes in Binary Tree](https://neetcode.io/problems/count-good-nodes-in-binary-tree/question) | Trees | Medium | [folder](07-trees/054-count-good-nodes-in-binary-tree) |  |
| 055 | [Valid Binary Search Tree](https://neetcode.io/problems/valid-binary-search-tree/question) | Trees | Medium | [folder](07-trees/055-valid-binary-search-tree) |  |
| 056 | [Kth Smallest Integer in BST](https://neetcode.io/problems/kth-smallest-integer-in-bst/question) | Trees | Medium | [folder](07-trees/056-kth-smallest-integer-in-bst) |  |
| 057 | [Construct Binary Tree from Preorder and Inorder Traversal](https://neetcode.io/problems/binary-tree-from-preorder-and-inorder-traversal/question) | Trees | Medium | [folder](07-trees/057-binary-tree-from-preorder-and-inorder-traversal) |  |
| 058 | [Binary Tree Maximum Path Sum](https://neetcode.io/problems/binary-tree-maximum-path-sum/question) | Trees | Hard | [folder](07-trees/058-binary-tree-maximum-path-sum) |  |
| 059 | [Serialize and Deserialize Binary Tree](https://neetcode.io/problems/serialize-and-deserialize-binary-tree/question) | Trees | Hard | [folder](07-trees/059-serialize-and-deserialize-binary-tree) |  |
| 060 | [Kth Largest Element in a Stream](https://neetcode.io/problems/kth-largest-integer-in-a-stream/question) | Heap / Priority Queue | Easy | [folder](08-heap-priority-queue/060-kth-largest-integer-in-a-stream) |  |
| 061 | [Last Stone Weight](https://neetcode.io/problems/last-stone-weight/question) | Heap / Priority Queue | Easy | [folder](08-heap-priority-queue/061-last-stone-weight) |  |
| 062 | [K Closest Points to Origin](https://neetcode.io/problems/k-closest-points-to-origin/question) | Heap / Priority Queue | Medium | [folder](08-heap-priority-queue/062-k-closest-points-to-origin) |  |
| 063 | [Kth Largest Element in an Array](https://neetcode.io/problems/kth-largest-element-in-an-array/question) | Heap / Priority Queue | Medium | [folder](08-heap-priority-queue/063-kth-largest-element-in-an-array) |  |
| 064 | [Task Scheduler](https://neetcode.io/problems/task-scheduling/question) | Heap / Priority Queue | Medium | [folder](08-heap-priority-queue/064-task-scheduling) |  |
| 065 | [Design Twitter](https://neetcode.io/problems/design-twitter-feed/question) | Heap / Priority Queue | Medium | [folder](08-heap-priority-queue/065-design-twitter-feed) |  |
| 066 | [Find Median From Data Stream](https://neetcode.io/problems/find-median-in-a-data-stream/question) | Heap / Priority Queue | Hard | [folder](08-heap-priority-queue/066-find-median-in-a-data-stream) |  |
| 067 | [Subsets](https://neetcode.io/problems/subsets/question) | Backtracking | Medium | [folder](09-backtracking/067-subsets) |  |
| 068 | [Combination Sum](https://neetcode.io/problems/combination-target-sum/question) | Backtracking | Medium | [folder](09-backtracking/068-combination-target-sum) |  |
| 069 | [Combination Sum II](https://neetcode.io/problems/combination-target-sum-ii/question) | Backtracking | Medium | [folder](09-backtracking/069-combination-target-sum-ii) |  |
| 070 | [Permutations](https://neetcode.io/problems/permutations/question) | Backtracking | Medium | [folder](09-backtracking/070-permutations) |  |
| 071 | [Subsets II](https://neetcode.io/problems/subsets-ii/question) | Backtracking | Medium | [folder](09-backtracking/071-subsets-ii) |  |
| 072 | [Generate Parentheses](https://neetcode.io/problems/generate-parentheses/question) | Backtracking | Medium | [folder](09-backtracking/072-generate-parentheses) |  |
| 073 | [Word Search](https://neetcode.io/problems/search-for-word/question) | Backtracking | Medium | [folder](09-backtracking/073-search-for-word) |  |
| 074 | [Palindrome Partitioning](https://neetcode.io/problems/palindrome-partitioning/question) | Backtracking | Medium | [folder](09-backtracking/074-palindrome-partitioning) |  |
| 075 | [Letter Combinations of a Phone Number](https://neetcode.io/problems/combinations-of-a-phone-number/question) | Backtracking | Medium | [folder](09-backtracking/075-combinations-of-a-phone-number) |  |
| 076 | [N-Queens](https://neetcode.io/problems/n-queens/question) | Backtracking | Hard | [folder](09-backtracking/076-n-queens) |  |
| 077 | [Implement Trie (Prefix Tree)](https://neetcode.io/problems/implement-prefix-tree/question) | Tries | Medium | [folder](10-tries/077-implement-prefix-tree) |  |
| 078 | [Design Add and Search Word Data Structure](https://neetcode.io/problems/design-word-search-data-structure/question) | Tries | Medium | [folder](10-tries/078-design-word-search-data-structure) |  |
| 079 | [Word Search II](https://neetcode.io/problems/search-for-word-ii/question) | Tries | Hard | [folder](10-tries/079-search-for-word-ii) |  |
| 080 | [Number of Islands](https://neetcode.io/problems/count-number-of-islands/question) | Graphs | Medium | [folder](11-graphs/080-count-number-of-islands) |  |
| 081 | [Max Area of Island](https://neetcode.io/problems/max-area-of-island/question) | Graphs | Medium | [folder](11-graphs/081-max-area-of-island) |  |
| 082 | [Clone Graph](https://neetcode.io/problems/clone-graph/question) | Graphs | Medium | [folder](11-graphs/082-clone-graph) |  |
| 083 | [Islands and Treasure](https://neetcode.io/problems/islands-and-treasure/question) | Graphs | Medium | [folder](11-graphs/083-islands-and-treasure) |  |
| 084 | [Rotting Fruit](https://neetcode.io/problems/rotting-fruit/question) | Graphs | Medium | [folder](11-graphs/084-rotting-fruit) |  |
| 085 | [Pacific Atlantic Water Flow](https://neetcode.io/problems/pacific-atlantic-water-flow/question) | Graphs | Medium | [folder](11-graphs/085-pacific-atlantic-water-flow) |  |
| 086 | [Surrounded Regions](https://neetcode.io/problems/surrounded-regions/question) | Graphs | Medium | [folder](11-graphs/086-surrounded-regions) |  |
| 087 | [Course Schedule](https://neetcode.io/problems/course-schedule/question) | Graphs | Medium | [folder](11-graphs/087-course-schedule) |  |
| 088 | [Course Schedule II](https://neetcode.io/problems/course-schedule-ii/question) | Graphs | Medium | [folder](11-graphs/088-course-schedule-ii) |  |
| 089 | [Graph Valid Tree](https://neetcode.io/problems/valid-tree/question) | Graphs | Medium | [folder](11-graphs/089-valid-tree) |  |
| 090 | [Number of Connected Components in an Undirected Graph](https://neetcode.io/problems/count-connected-components/question) | Graphs | Medium | [folder](11-graphs/090-count-connected-components) |  |
| 091 | [Redundant Connection](https://neetcode.io/problems/redundant-connection/question) | Graphs | Medium | [folder](11-graphs/091-redundant-connection) |  |
| 092 | [Word Ladder](https://neetcode.io/problems/word-ladder/question) | Graphs | Hard | [folder](11-graphs/092-word-ladder) |  |
| 093 | [Network Delay Time](https://neetcode.io/problems/network-delay-time/question) | Advanced Graphs | Medium | [folder](12-advanced-graphs/093-network-delay-time) |  |
| 094 | [Reconstruct Flight Path](https://neetcode.io/problems/reconstruct-flight-path/question) | Advanced Graphs | Hard | [folder](12-advanced-graphs/094-reconstruct-flight-path) |  |
| 095 | [Min Cost to Connect Points](https://neetcode.io/problems/min-cost-to-connect-points/question) | Advanced Graphs | Medium | [folder](12-advanced-graphs/095-min-cost-to-connect-points) |  |
| 096 | [Swim in Rising Water](https://neetcode.io/problems/swim-in-rising-water/question) | Advanced Graphs | Hard | [folder](12-advanced-graphs/096-swim-in-rising-water) |  |
| 097 | [Alien Dictionary](https://neetcode.io/problems/foreign-dictionary/question) | Advanced Graphs | Hard | [folder](12-advanced-graphs/097-foreign-dictionary) |  |
| 098 | [Cheapest Flights Within K Stops](https://neetcode.io/problems/cheapest-flight-path/question) | Advanced Graphs | Medium | [folder](12-advanced-graphs/098-cheapest-flight-path) |  |
| 099 | [Climbing Stairs](https://neetcode.io/problems/climbing-stairs/question) | 1-D Dynamic Programming | Easy | [folder](13-1d-dynamic-programming/099-climbing-stairs) |  |
| 100 | [Min Cost Climbing Stairs](https://neetcode.io/problems/min-cost-climbing-stairs/question) | 1-D Dynamic Programming | Easy | [folder](13-1d-dynamic-programming/100-min-cost-climbing-stairs) |  |
| 101 | [House Robber](https://neetcode.io/problems/house-robber/question) | 1-D Dynamic Programming | Medium | [folder](13-1d-dynamic-programming/101-house-robber) |  |
| 102 | [House Robber II](https://neetcode.io/problems/house-robber-ii/question) | 1-D Dynamic Programming | Medium | [folder](13-1d-dynamic-programming/102-house-robber-ii) |  |
| 103 | [Longest Palindromic Substring](https://neetcode.io/problems/longest-palindromic-substring/question) | 1-D Dynamic Programming | Medium | [folder](13-1d-dynamic-programming/103-longest-palindromic-substring) |  |
| 104 | [Palindromic Substrings](https://neetcode.io/problems/palindromic-substrings/question) | 1-D Dynamic Programming | Medium | [folder](13-1d-dynamic-programming/104-palindromic-substrings) |  |
| 105 | [Decode Ways](https://neetcode.io/problems/decode-ways/question) | 1-D Dynamic Programming | Medium | [folder](13-1d-dynamic-programming/105-decode-ways) |  |
| 106 | [Coin Change](https://neetcode.io/problems/coin-change/question) | 1-D Dynamic Programming | Medium | [folder](13-1d-dynamic-programming/106-coin-change) |  |
| 107 | [Maximum Product Subarray](https://neetcode.io/problems/maximum-product-subarray/question) | 1-D Dynamic Programming | Medium | [folder](13-1d-dynamic-programming/107-maximum-product-subarray) |  |
| 108 | [Word Break](https://neetcode.io/problems/word-break/question) | 1-D Dynamic Programming | Medium | [folder](13-1d-dynamic-programming/108-word-break) |  |
| 109 | [Longest Increasing Subsequence](https://neetcode.io/problems/longest-increasing-subsequence/question) | 1-D Dynamic Programming | Medium | [folder](13-1d-dynamic-programming/109-longest-increasing-subsequence) |  |
| 110 | [Partition Equal Subset Sum](https://neetcode.io/problems/partition-equal-subset-sum/question) | 1-D Dynamic Programming | Medium | [folder](13-1d-dynamic-programming/110-partition-equal-subset-sum) |  |
| 111 | [Unique Paths](https://neetcode.io/problems/count-paths/question) | 2-D Dynamic Programming | Medium | [folder](14-2d-dynamic-programming/111-count-paths) |  |
| 112 | [Longest Common Subsequence](https://neetcode.io/problems/longest-common-subsequence/question) | 2-D Dynamic Programming | Medium | [folder](14-2d-dynamic-programming/112-longest-common-subsequence) |  |
| 113 | [Best Time to Buy and Sell Stock with Cooldown](https://neetcode.io/problems/buy-and-sell-crypto-with-cooldown/question) | 2-D Dynamic Programming | Medium | [folder](14-2d-dynamic-programming/113-buy-and-sell-crypto-with-cooldown) |  |
| 114 | [Coin Change II](https://neetcode.io/problems/coin-change-ii/question) | 2-D Dynamic Programming | Medium | [folder](14-2d-dynamic-programming/114-coin-change-ii) |  |
| 115 | [Target Sum](https://neetcode.io/problems/target-sum/question) | 2-D Dynamic Programming | Medium | [folder](14-2d-dynamic-programming/115-target-sum) |  |
| 116 | [Interleaving String](https://neetcode.io/problems/interleaving-string/question) | 2-D Dynamic Programming | Medium | [folder](14-2d-dynamic-programming/116-interleaving-string) |  |
| 117 | [Longest Increasing Path in Matrix](https://neetcode.io/problems/longest-increasing-path-in-matrix/question) | 2-D Dynamic Programming | Hard | [folder](14-2d-dynamic-programming/117-longest-increasing-path-in-matrix) |  |
| 118 | [Distinct Subsequences](https://neetcode.io/problems/count-subsequences/question) | 2-D Dynamic Programming | Hard | [folder](14-2d-dynamic-programming/118-count-subsequences) |  |
| 119 | [Edit Distance](https://neetcode.io/problems/edit-distance/question) | 2-D Dynamic Programming | Medium | [folder](14-2d-dynamic-programming/119-edit-distance) |  |
| 120 | [Burst Balloons](https://neetcode.io/problems/burst-balloons/question) | 2-D Dynamic Programming | Hard | [folder](14-2d-dynamic-programming/120-burst-balloons) |  |
| 121 | [Regular Expression Matching](https://neetcode.io/problems/regular-expression-matching/question) | 2-D Dynamic Programming | Hard | [folder](14-2d-dynamic-programming/121-regular-expression-matching) |  |
| 122 | [Maximum Subarray](https://neetcode.io/problems/maximum-subarray/question) | Greedy | Medium | [folder](15-greedy/122-maximum-subarray) |  |
| 123 | [Jump Game](https://neetcode.io/problems/jump-game/question) | Greedy | Medium | [folder](15-greedy/123-jump-game) |  |
| 124 | [Jump Game II](https://neetcode.io/problems/jump-game-ii/question) | Greedy | Medium | [folder](15-greedy/124-jump-game-ii) |  |
| 125 | [Gas Station](https://neetcode.io/problems/gas-station/question) | Greedy | Medium | [folder](15-greedy/125-gas-station) |  |
| 126 | [Hand of Straights](https://neetcode.io/problems/hand-of-straights/question) | Greedy | Medium | [folder](15-greedy/126-hand-of-straights) |  |
| 127 | [Merge Triplets to Form Target](https://neetcode.io/problems/merge-triplets-to-form-target/question) | Greedy | Medium | [folder](15-greedy/127-merge-triplets-to-form-target) |  |
| 128 | [Partition Labels](https://neetcode.io/problems/partition-labels/question) | Greedy | Medium | [folder](15-greedy/128-partition-labels) |  |
| 129 | [Valid Parenthesis String](https://neetcode.io/problems/valid-parenthesis-string/question) | Greedy | Medium | [folder](15-greedy/129-valid-parenthesis-string) |  |
| 130 | [Insert Interval](https://neetcode.io/problems/insert-new-interval/question) | Intervals | Medium | [folder](16-intervals/130-insert-new-interval) |  |
| 131 | [Merge Intervals](https://neetcode.io/problems/merge-intervals/question) | Intervals | Medium | [folder](16-intervals/131-merge-intervals) |  |
| 132 | [Non-overlapping Intervals](https://neetcode.io/problems/non-overlapping-intervals/question) | Intervals | Medium | [folder](16-intervals/132-non-overlapping-intervals) | ✅ |
| 133 | [Meeting Rooms](https://neetcode.io/problems/meeting-schedule/question) | Intervals | Easy | [folder](16-intervals/133-meeting-schedule) | ✅ |
| 134 | [Meeting Rooms II](https://neetcode.io/problems/meeting-schedule-ii/question) | Intervals | Medium | [folder](16-intervals/134-meeting-schedule-ii) |  |
| 135 | [Minimum Interval to Include Each Query](https://neetcode.io/problems/minimum-interval-including-query/question) | Intervals | Hard | [folder](16-intervals/135-minimum-interval-including-query) |  |
| 136 | [Rotate Image](https://neetcode.io/problems/rotate-matrix/question) | Math & Geometry | Medium | [folder](17-math-geometry/136-rotate-matrix) |  |
| 137 | [Spiral Matrix](https://neetcode.io/problems/spiral-matrix/question) | Math & Geometry | Medium | [folder](17-math-geometry/137-spiral-matrix) |  |
| 138 | [Set Matrix Zeroes](https://neetcode.io/problems/set-zeroes-in-matrix/question) | Math & Geometry | Medium | [folder](17-math-geometry/138-set-zeroes-in-matrix) |  |
| 139 | [Non-Cyclical Number](https://neetcode.io/problems/non-cyclical-number/question) | Math & Geometry | Easy | [folder](17-math-geometry/139-non-cyclical-number) |  |
| 140 | [Plus One](https://neetcode.io/problems/plus-one/question) | Math & Geometry | Easy | [folder](17-math-geometry/140-plus-one) |  |
| 141 | [Pow(x, n)](https://neetcode.io/problems/pow-x-n/question) | Math & Geometry | Medium | [folder](17-math-geometry/141-pow-x-n) |  |
| 142 | [Multiply Strings](https://neetcode.io/problems/multiply-strings/question) | Math & Geometry | Medium | [folder](17-math-geometry/142-multiply-strings) |  |
| 143 | [Detect Squares](https://neetcode.io/problems/count-squares/question) | Math & Geometry | Medium | [folder](17-math-geometry/143-count-squares) |  |
| 144 | [Single Number](https://neetcode.io/problems/single-number/question) | Bit Manipulation | Easy | [folder](18-bit-manipulation/144-single-number) | ✅ |
| 145 | [Number of 1 Bits](https://neetcode.io/problems/number-of-one-bits/question) | Bit Manipulation | Easy | [folder](18-bit-manipulation/145-number-of-one-bits) | ✅ |
| 146 | [Counting Bits](https://neetcode.io/problems/counting-bits/question) | Bit Manipulation | Easy | [folder](18-bit-manipulation/146-counting-bits) | ✅ |
| 147 | [Reverse Bits](https://neetcode.io/problems/reverse-bits/question) | Bit Manipulation | Easy | [folder](18-bit-manipulation/147-reverse-bits) |  |
| 148 | [Missing Number](https://neetcode.io/problems/missing-number/question) | Bit Manipulation | Easy | [folder](18-bit-manipulation/148-missing-number) | ✅ |
| 149 | [Sum of Two Integers](https://neetcode.io/problems/sum-of-two-integers/question) | Bit Manipulation | Medium | [folder](18-bit-manipulation/149-sum-of-two-integers) | ✅ |
| 150 | [Reverse Integer](https://neetcode.io/problems/reverse-integer/question) | Bit Manipulation | Medium | [folder](18-bit-manipulation/150-reverse-integer) | ✅ |
