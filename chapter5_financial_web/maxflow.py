"""Maximum-flow algorithms for Chapter Five (The Financial Web).

Four methods share one residual-graph representation:
  * naive_greedy       - push along any s-t path, never undo (no backward edges)
  * greedy_bfs         - the same, but it picks the shortest path each time
  * ford_fulkerson_dfs - augmenting paths found by DFS in the residual graph
  * edmonds_karp       - augmenting paths found by BFS (shortest in edges)

Edges are given as a list of (u, v, capacity) with integer vertex ids
0..n-1 and nonnegative integer capacities.
"""
from collections import deque
from itertools import combinations


class Residual:
    """Paired-edge residual graph: edge e and e ^ 1 are mutual reverses.

    Forward copy of input edge i is 2*i, its reverse is 2*i + 1.
    res[e] is the remaining residual capacity of edge e.
    """

    def __init__(self, n, edges):
        self.n = n
        self.adj = [[] for _ in range(n)]
        self.to = []
        self.cap = []
        for u, v, c in edges:
            if c < 0:
                raise ValueError("capacities must be nonnegative")
            self.adj[u].append(len(self.to))
            self.to.append(v)
            self.cap.append(c)
            self.adj[v].append(len(self.to))
            self.to.append(u)
            self.cap.append(0)
        self.res = self.cap[:]

    def augment(self, path, allow_undo=True):
        """Push the bottleneck amount along a list of edge ids."""
        b = min(self.res[e] for e in path)
        for e in path:
            self.res[e] -= b
            if allow_undo:
                self.res[e ^ 1] += b
        return b

    def edge_flows(self):
        return [self.cap[2 * i] - self.res[2 * i] for i in range(len(self.to) // 2)]

    def reachable(self, s):
        """Vertices reachable from s using edges with positive residual capacity."""
        seen = [False] * self.n
        seen[s] = True
        q = deque([s])
        while q:
            u = q.popleft()
            for e in self.adj[u]:
                v = self.to[e]
                if self.res[e] > 0 and not seen[v]:
                    seen[v] = True
                    q.append(v)
        return {v for v in range(self.n) if seen[v]}


def _path_from_parents(g, parent_edge, s, t):
    path = []
    v = t
    while v != s:
        e = parent_edge[v]
        path.append(e)
        v = g.to[e ^ 1]
    path.reverse()
    return path


def _bfs_path(g, s, t):
    parent_edge = [-1] * g.n
    parent_edge[s] = -2
    q = deque([s])
    while q:
        u = q.popleft()
        for e in g.adj[u]:
            v = g.to[e]
            if g.res[e] > 0 and parent_edge[v] == -1:
                parent_edge[v] = e
                if v == t:
                    return _path_from_parents(g, parent_edge, s, t)
                q.append(v)
    return None


def _dfs_path(g, s, t, forward_only=False):
    """Iterative DFS that tries neighbours in adjacency order."""
    parent_edge = [-1] * g.n
    parent_edge[s] = -2
    it = [0] * g.n
    stack = [s]
    while stack:
        u = stack[-1]
        if u == t:
            return _path_from_parents(g, parent_edge, s, t)
        adv = False
        adj = g.adj[u]
        while it[u] < len(adj):
            e = adj[it[u]]
            it[u] += 1
            if forward_only and (e & 1):
                continue
            v = g.to[e]
            if g.res[e] > 0 and parent_edge[v] == -1:
                parent_edge[v] = e
                stack.append(v)
                adv = True
                break
        if not adv:
            stack.pop()
    return None


def _run(n, edges, s, t, find_path, allow_undo, trace):
    if s == t:
        raise ValueError("source and sink must differ")
    g = Residual(n, edges)
    value = 0
    augmentations = 0
    while True:
        path = find_path(g, s, t)
        if path is None:
            break
        b = g.augment(path, allow_undo)
        value += b
        augmentations += 1
        if trace is not None:
            nodes = [s] + [g.to[e] for e in path]
            trace.append((nodes, b, [e for e in path]))
    S = g.reachable(s)
    return {
        "value": value,
        "flows": g.edge_flows(),
        "cut_S": S,
        "augmentations": augmentations,
    }


def edmonds_karp(n, edges, s, t, trace=None):
    return _run(n, edges, s, t, _bfs_path, True, trace)


def ford_fulkerson_dfs(n, edges, s, t, trace=None):
    return _run(n, edges, s, t, _dfs_path, True, trace)


def naive_greedy(n, edges, s, t, trace=None):
    return _run(n, edges, s, t,
                lambda g, a, b: _dfs_path(g, a, b, forward_only=True),
                False, trace)


def greedy_bfs(n, edges, s, t, trace=None):
    # Without undo, the backward edges keep a residual capacity of 0,
    # so BFS never uses them.
    return _run(n, edges, s, t, _bfs_path, False, trace)


# ---------------------------------------------------------------- checks

def cut_capacity(edges, S):
    return sum(c for u, v, c in edges if u in S and v not in S)


def check_feasible(n, edges, flows, s, t):
    """Return the flow value if the allocation is feasible, else raise."""
    bal = [0] * n
    for (u, v, c), f in zip(edges, flows):
        if not (0 <= f <= c):
            raise AssertionError(f"capacity violated on {u}->{v}: {f}/{c}")
        bal[u] -= f
        bal[v] += f
    for v in range(n):
        if v not in (s, t) and bal[v] != 0:
            raise AssertionError(f"conservation violated at {v}: {bal[v]}")
    if -bal[s] != bal[t]:
        raise AssertionError("source outflow differs from sink inflow")
    return bal[t]


def brute_force_min_cuts(n, edges, s, t):
    """Enumerate all 2^(n-2) s-t cuts; return (min capacity, list of S sets)."""
    others = [v for v in range(n) if v not in (s, t)]
    best, best_sets = None, []
    for k in range(len(others) + 1):
        for extra in combinations(others, k):
            S = {s, *extra}
            c = cut_capacity(edges, S)
            if best is None or c < best:
                best, best_sets = c, [S]
            elif c == best:
                best_sets.append(S)
    return best, best_sets
