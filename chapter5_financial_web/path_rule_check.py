"""Which matters more for flow quality: the route rule or the ability to undo?

experiment.py compares greedy (depth-first routes, no undo) with Edmonds-Karp
(breadth-first routes, undo), so two things differ at once. This script tests
all four combinations on the same networks, plus ten more with 1,000 accounts.

Run: python path_rule_check.py
Writes results/path_rule_check.csv. Flow values and rounds do not depend on
the computer, so nothing is timed here.
"""
import csv

from experiment import generate
from maxflow import (check_feasible, edmonds_karp, ford_fulkerson_dfs,
                     greedy_bfs, naive_greedy)

METHODS = [("DFS", "no", naive_greedy), ("DFS", "yes", ford_fulkerson_dfs),
           ("BFS", "no", greedy_bfs), ("BFS", "yes", edmonds_karp)]
NETWORKS = [(250, 5250), (1000, 6000), (4000, 9000)] + [(1000, k) for k in range(10)]


def main():
    with open("results/path_rule_check.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["n", "seed", "route_rule", "undo", "flow", "percent_of_max", "rounds"])
        for n, seed in NETWORKS:
            net = generate(n, 20, seed)
            best = edmonds_karp(*net)["value"]
            for rule, undo, fn in METHODS:
                r = fn(*net)
                check_feasible(n, net[1], r["flows"], net[2], net[3])
                pct = 100 * r["value"] / best
                w.writerow([n, seed, rule, undo, r["value"], f"{pct:.2f}", r["augmentations"]])
                print(f"n={n:<5} seed={seed:<5} {rule} undo={undo:<3} "
                      f"{pct:6.2f}%  {r['augmentations']} rounds")


if __name__ == "__main__":
    main()
