"""Shared helpers for the NeetCode 150 autotests.

The tests in each problem folder load that folder's solution.py, turn the
example inputs into the right shapes (linked lists, trees, graphs, ...) and
compare your answer with the expected output from the problem page.
"""
import importlib.util
import math
import os
import sys
from collections import deque
from typing import List, Optional  # noqa: F401  (re-exported for solutions)

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)


# ---------------------------------------------------------------- node types
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __repr__(self):
        return f"ListNode({self.val})"


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self):
        return f"TreeNode({self.val})"


class RandomNode:
    """Node for Copy Linked List with Random Pointer."""
    def __init__(self, x: int = 0, next=None, random=None):
        self.val = int(x)
        self.next = next
        self.random = random


class GraphNode:
    """Node for Clone Graph."""
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end


# ------------------------------------------------------------ loading
def load_solution(test_file):
    """Import the solution.py that sits next to the given test file."""
    folder = os.path.dirname(os.path.abspath(test_file))
    path = os.path.join(folder, "solution.py")
    name = "nc_solution_" + os.path.basename(folder).replace("-", "_")
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


# ------------------------------------------------------------ converters
def build_list(vals):
    dummy = cur = ListNode()
    for v in vals:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def list_to_vals(head, limit=10000):
    out = []
    while head is not None and len(out) < limit:
        out.append(head.val)
        head = head.next
    return out


def build_tree(vals):
    if not vals or vals[0] is None:
        return None
    root = TreeNode(vals[0])
    q = deque([root])
    i = 1
    while q and i < len(vals):
        node = q.popleft()
        if i < len(vals) and vals[i] is not None:
            node.left = TreeNode(vals[i])
            q.append(node.left)
        i += 1
        if i < len(vals) and vals[i] is not None:
            node.right = TreeNode(vals[i])
            q.append(node.right)
        i += 1
    return root


def tree_to_vals(root):
    if root is None:
        return []
    out, q = [], deque([root])
    while q:
        assert len(out) < 100000, "tree is too big (does it contain a cycle?)"
        node = q.popleft()
        if node is None:
            out.append(None)
            continue
        out.append(node.val)
        q.append(node.left)
        q.append(node.right)
    while out and out[-1] is None:
        out.pop()
    return out


def find_node(root, val):
    stack = [root]
    while stack:
        n = stack.pop()
        if n is None:
            continue
        if n.val == val:
            return n
        stack += [n.left, n.right]
    raise ValueError(f"value {val} not in tree")


def build_random_list(pairs):
    nodes = [RandomNode(v) for v, _ in pairs]
    for i, (_, r) in enumerate(pairs):
        if i + 1 < len(nodes):
            nodes[i].next = nodes[i + 1]
        nodes[i].random = nodes[r] if r is not None else None
    return nodes[0] if nodes else None


def random_list_to_pairs(head):
    nodes, seen = [], {}
    while head is not None and len(nodes) < 10000:
        seen[id(head)] = len(nodes)
        nodes.append(head)
        head = head.next
    return [[n.val, seen.get(id(n.random)) if n.random is not None else None] for n in nodes]


def build_graph(adj):
    if not adj:
        return None
    nodes = [GraphNode(i + 1) for i in range(len(adj))]
    for i, nbrs in enumerate(adj):
        nodes[i].neighbors = [nodes[j - 1] for j in nbrs]
    return nodes[0]


def graph_nodes(node):
    seen, order, q = {}, [], deque([node] if node is not None else [])
    while q:
        n = q.popleft()
        if id(n) in seen:
            continue
        seen[id(n)] = n
        order.append(n)
        q.extend(n.neighbors)
    return order


def graph_to_adj(node):
    nodes = graph_nodes(node)
    if not nodes:
        return []
    by_val = {n.val: n for n in nodes}
    missing = [v for v in range(1, max(by_val) + 1) if v not in by_val]
    assert not missing, f"graph is missing nodes {missing}"
    return [sorted(nb.val for nb in by_val[v].neighbors) for v in range(1, max(by_val) + 1)]


CONVERT_IN = {
    "linked": build_list,
    "linked_many": lambda lists: [build_list(x) for x in lists],
    "tree": build_tree,
    "intervals": lambda xs: [Interval(a, b) for a, b in xs],
    "random_list": build_random_list,
    "graph": build_graph,
}
CONVERT_OUT = {
    "linked": list_to_vals,
    "tree": tree_to_vals,
    "random_list": random_list_to_pairs,
    "graph": graph_to_adj,
}


# ------------------------------------------------------------ comparing
def _norm_deep(x):
    if isinstance(x, (list, tuple)):
        items = [_norm_deep(i) for i in x]
        return sorted(items, key=repr)
    return x


def _norm_outer(x):
    return sorted((list(i) if isinstance(i, tuple) else i for i in x), key=repr)


def compare(got, expected, mode):
    if mode == "exact":
        assert got == expected
    elif mode == "unordered":       # order of the outer list does not matter
        assert got is not None, "returned None"
        assert _norm_outer(got) == _norm_outer(expected)
    elif mode == "unordered_deep":  # order does not matter at any level
        assert got is not None, "returned None"
        assert _norm_deep(got) == _norm_deep(expected)
    elif mode == "float":
        assert got is not None, "returned None"
        assert math.isclose(got, expected, rel_tol=1e-5, abs_tol=1e-5)
    else:
        raise ValueError(mode)


def _check_course_order(got, n, prereqs, expected):
    if expected == []:
        assert got == []
        return
    assert got is not None and sorted(got) == list(range(n)), f"not an ordering of 0..{n-1}: {got}"
    pos = {c: i for i, c in enumerate(got)}
    for a, b in prereqs:
        assert pos[b] < pos[a], f"course {b} must come before {a}"


def _check_alien(got, words, expected):
    if expected == "":
        assert got == ""
        return
    letters = set("".join(words))
    assert got is not None and len(got) == len(set(got)) and set(got) == letters, f"bad letter set: {got!r}"
    rank = {c: i for i, c in enumerate(got)}
    key = lambda w: [rank[c] for c in w]
    assert [key(w) for w in words] == sorted(key(w) for w in words), f"{got!r} does not order the words"


# ------------------------------------------------------------ runners
def run_solution(mod, method, args, expected, spec):
    """Run one example for a 'class Solution' problem."""
    arg_kinds = spec.get("args", {})
    sol = mod.Solution()
    special = spec.get("special")

    if special == "codec_roundtrip":     # Encode and Decode Strings
        got = sol.decode(sol.encode(list(args[0])))
        return compare(got, expected, "exact")
    if special == "cycle":               # Linked List Cycle Detection
        vals, index = args
        head = build_list(vals)
        if index >= 0 and head is not None:
            nodes, cur = [], head
            while cur:
                nodes.append(cur)
                cur = cur.next
            nodes[-1].next = nodes[index]
        return compare(getattr(sol, method)(head), expected, "exact")
    if special == "lca":                 # Lowest Common Ancestor in BST
        root = build_tree(args[0])
        got = getattr(sol, method)(root, find_node(root, args[1]), find_node(root, args[2]))
        assert got is not None, "returned None"
        return compare(got.val, expected, "exact")

    real = []
    for i, a in enumerate(args):
        kind = arg_kinds.get(str(i))
        real.append(CONVERT_IN[kind](a) if kind else a)
    got = getattr(sol, method)(*real)

    if special == "any_longest_palindrome":
        s = args[0]
        assert isinstance(got, str) and got in s, f"{got!r} is not a substring of {s!r}"
        assert got == got[::-1], f"{got!r} is not a palindrome"
        assert len(got) == len(expected), f"length {len(got)}, expected {len(expected)} (e.g. {expected!r})"
        return
    if special == "course_order":
        return _check_course_order(got, args[0], args[1], expected)
    if special == "alien":
        return _check_alien(got, args[0], expected)
    if special == "random_list" or special == "graph":
        # must be a deep copy: no node of the original may appear in the answer
        if special == "random_list":
            orig, cur = set(), real[0]
            while cur:
                orig.add(id(cur)); cur = cur.next
            cur, steps = got, 0
            while cur and steps < 10000:
                assert id(cur) not in orig, "answer reuses a node from the original list"
                assert cur.random is None or id(cur.random) not in orig, "a random pointer points into the original list"
                cur, steps = cur.next, steps + 1
        else:
            orig = {id(n) for n in graph_nodes(real[0])}
            assert not any(id(n) in orig for n in graph_nodes(got)), "answer reuses a node from the original graph"

    if "inplace" in spec:                # the method changes an argument instead of returning
        idx = spec["inplace"]
        got = real[idx]
        kind = arg_kinds.get(str(idx))
        if kind in CONVERT_OUT:
            got = CONVERT_OUT[kind](got)
    elif spec.get("ret") in CONVERT_OUT:
        got = CONVERT_OUT[spec["ret"]](got)
    compare(got, expected, spec.get("mode", "exact"))


def run_design(mod, class_name, ops, args, expected, spec):
    """Run a sequence of operations on a design-problem class.

    ops[0] is the constructor; expected[i] is the return value of ops[i]
    (None for the constructor and for methods that return nothing)."""
    cls = getattr(mod, class_name)
    obj = cls(*args[0])
    assert expected[0] is None
    for i in range(1, len(ops)):
        got = getattr(obj, ops[i])(*args[i])
        want = expected[i]
        if isinstance(want, float):
            compare(got, want, "float")
        else:
            assert got == want, f"step {i}: {ops[i]}{tuple(args[i])} returned {got!r}, expected {want!r}"


def run_tree_codec(mod, vals):
    """Serialize and Deserialize Binary Tree: decode(encode(tree)) must give the same tree."""
    codec = mod.Codec()
    data = codec.serialize(build_tree(vals))
    assert isinstance(data, str), "serialize must return a string"
    assert tree_to_vals(codec.deserialize(data)) == vals


# ------------------------------------------------------------ large inputs
# A tiny fixed random number generator, so the "large" tests build exactly the
# same inputs on every machine and every Python version.
def _lcg(seed):
    x = (seed * 2654435761 + 12345) % (1 << 64)
    while True:
        x = (x * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        yield x >> 33


def rand_ints(n, lo, hi, seed):
    """n pseudo-random integers in [lo, hi], the same for a given seed."""
    g = _lcg(seed)
    span = hi - lo + 1
    return [lo + next(g) % span for _ in range(n)]


def rand_str(n, alphabet, seed):
    """A pseudo-random string of length n over the given alphabet."""
    return "".join(alphabet[i] for i in rand_ints(n, 0, len(alphabet) - 1, seed))
