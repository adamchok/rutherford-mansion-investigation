"""Unit tests. Run: python3 -m unittest -v test_maxflow"""
import random
import unittest

import networkx as nx

from maxflow import (edmonds_karp, ford_fulkerson_dfs, naive_greedy,
                     check_feasible, cut_capacity, brute_force_min_cuts)
from exhibit_e import N, EDGES, S, T


def random_graph(n, m, max_cap, rng):
    edges = []
    for _ in range(m):
        u, v = rng.randrange(n), rng.randrange(n)
        if u != v:
            edges.append((u, v, rng.randint(0, max_cap)))
    return edges


class ExhibitE(unittest.TestCase):
    def test_value_cut_and_feasibility(self):
        for fn in (edmonds_karp, ford_fulkerson_dfs):
            r = fn(N, EDGES, S, T)
            self.assertEqual(r["value"], 20)
            self.assertEqual(check_feasible(N, EDGES, r["flows"], S, T), 20)
            self.assertEqual(cut_capacity(EDGES, r["cut_S"]), 20)

    def test_against_networkx(self):
        G = nx.DiGraph()
        for u, v, c in EDGES:
            G.add_edge(u, v, capacity=c)
        self.assertEqual(nx.maximum_flow_value(G, S, T), 20)


class GreedyCounterexample(unittest.TestCase):
    # s=0, a=1, b=2, t=3; greedy takes s-a-b-t first and is then stuck at 1
    EDGES = [(0, 1, 1), (0, 2, 1), (1, 2, 1), (1, 3, 1), (2, 3, 1)]

    def test_greedy_is_suboptimal(self):
        self.assertEqual(naive_greedy(4, self.EDGES, 0, 3)["value"], 1)

    def test_residual_methods_recover(self):
        trace = []
        r = ford_fulkerson_dfs(4, self.EDGES, 0, 3, trace)
        self.assertEqual(r["value"], 2)
        # second path must use the backward edge b->a (odd edge id)
        self.assertTrue(any(e & 1 for e in trace[1][2]))
        self.assertEqual(edmonds_karp(4, self.EDGES, 0, 3)["value"], 2)


class BoundaryCases(unittest.TestCase):
    def test_sink_unreachable(self):
        r = edmonds_karp(4, [(0, 1, 5), (2, 3, 5)], 0, 3)
        self.assertEqual(r["value"], 0)
        self.assertEqual(r["cut_S"], {0, 1})
        self.assertEqual(r["flows"], [0, 0])

    def test_zero_capacity_edge(self):
        self.assertEqual(edmonds_karp(2, [(0, 1, 0)], 0, 1)["value"], 0)

    def test_parallel_edges_add(self):
        self.assertEqual(edmonds_karp(2, [(0, 1, 3), (0, 1, 4)], 0, 1)["value"], 7)

    def test_cycle_and_edge_into_source(self):
        edges = [(0, 1, 5), (1, 2, 5), (2, 1, 5), (2, 0, 9), (2, 3, 4)]
        r = edmonds_karp(4, edges, 0, 3)
        self.assertEqual(r["value"], 4)
        check_feasible(4, edges, r["flows"], 0, 3)

    def test_no_edges(self):
        self.assertEqual(edmonds_karp(3, [], 0, 2)["value"], 0)

    def test_source_equals_sink_rejected(self):
        with self.assertRaises(ValueError):
            edmonds_karp(2, [(0, 1, 1)], 0, 0)

    def test_negative_capacity_rejected(self):
        with self.assertRaises(ValueError):
            edmonds_karp(2, [(0, 1, -1)], 0, 1)


class RandomisedAgreement(unittest.TestCase):
    def test_small_graphs_against_brute_force_and_networkx(self):
        rng = random.Random(2026)
        for _ in range(300):
            n = rng.randint(2, 8)
            edges = random_graph(n, rng.randint(0, 20), 10, rng)
            s, t = 0, n - 1
            best, _ = brute_force_min_cuts(n, edges, s, t)
            G = nx.DiGraph()
            G.add_nodes_from(range(n))
            for u, v, c in edges:  # networkx DiGraph merges parallel edges
                if G.has_edge(u, v):
                    G[u][v]["capacity"] += c
                else:
                    G.add_edge(u, v, capacity=c)
            ref = nx.maximum_flow_value(G, s, t)
            for fn in (edmonds_karp, ford_fulkerson_dfs):
                r = fn(n, edges, s, t)
                self.assertEqual(r["value"], best)
                self.assertEqual(r["value"], ref)
                self.assertEqual(check_feasible(n, edges, r["flows"], s, t), best)
                self.assertEqual(cut_capacity(edges, r["cut_S"]), best)
            g = naive_greedy(n, edges, s, t)
            check_feasible(n, edges, g["flows"], s, t)
            self.assertLessEqual(g["value"], best)


if __name__ == "__main__":
    unittest.main()
