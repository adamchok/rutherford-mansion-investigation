"""Timing experiment: naive greedy vs Ford-Fulkerson (DFS) vs Edmonds-Karp.

Run: python3 experiment.py
Writes results/raw_results.csv (every timed run) and prints medians.
"""
import csv
import platform
import random
import statistics
import sys
import time

from maxflow import edmonds_karp, ford_fulkerson_dfs, naive_greedy, check_feasible

REPS = 5
SIZES = [250, 1000, 4000]        # vertices; edges are about 5n
CAP_RANGES = [10, 100, 1_000]    # second experiment, n = 1000
METHODS = [("greedy", naive_greedy), ("ff_dfs", ford_fulkerson_dfs),
           ("edmonds_karp", edmonds_karp)]


def generate(n, max_cap, seed):
    """Random transfer network: every vertex sends to 4 random others; the
    source fans out to n/10 vertices and n/10 vertices feed the sink."""
    rng = random.Random(seed)
    s, t = 0, n - 1
    edges = []
    for u in range(1, n - 1):
        for v in rng.sample(range(1, n - 1), 4):
            if v != u:
                edges.append((u, v, rng.randint(1, max_cap)))
    k = max(2, n // 10)
    for v in rng.sample(range(1, n - 1), k):
        edges.append((s, v, rng.randint(1, max_cap)))
    for u in rng.sample(range(1, n - 1), k):
        edges.append((u, t, rng.randint(1, max_cap)))
    return n, edges, s, t


def run_config(label, n, edges, s, t, writer, seed, max_cap):
    out = {}
    for name, fn in METHODS:
        times = []
        for rep in range(REPS):
            t0 = time.perf_counter()
            r = fn(n, edges, s, t)
            times.append((time.perf_counter() - t0) * 1000)
            check_feasible(n, edges, r["flows"], s, t)
            writer.writerow([label, n, len(edges), max_cap, seed, name, rep + 1,
                             f"{times[-1]:.3f}", r["value"], r["augmentations"]])
        out[name] = (statistics.median(times), r["value"], r["augmentations"])
    opt = out["edmonds_karp"][1]
    assert out["ff_dfs"][1] == opt
    return out, opt


def main():
    print(f"Python {sys.version.split()[0]} on {platform.platform()}")
    print(f"Processor: {platform.processor() or 'n/a'}; {REPS} reps per config\n")
    with open("results/raw_results.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["experiment", "n", "m", "max_cap", "seed", "method", "rep",
                    "ms", "flow_value", "augmentations"])

        print("Experiment 1: increasing size (capacities 1..20)")
        hdr = (f"{'n':>5} {'m':>6} | {'greedy ms':>9} {'FF-DFS ms':>9} {'EK ms':>9} | "
               f"{'opt':>5} {'greedy %':>8} | {'aug FF':>6} {'aug EK':>6}")
        print(hdr)
        for n in SIZES:
            seed = 5000 + n
            g = generate(n, 20, seed)
            res, opt = run_config("size", *g, w, seed, 20)
            q = 100 * res["greedy"][1] / opt if opt else 100.0
            print(f"{n:>5} {len(g[1]):>6} | {res['greedy'][0]:>9.1f} "
                  f"{res['ff_dfs'][0]:>9.1f} {res['edmonds_karp'][0]:>9.1f} | "
                  f"{opt:>5} {q:>7.1f}% | {res['ff_dfs'][2]:>6} {res['edmonds_karp'][2]:>6}")

        print("\nExperiment 2: wider capacity range (n = 1000, same seed)")
        print(f"{'max cap':>8} | {'FF-DFS ms':>9} {'EK ms':>9} | {'opt':>8} | "
              f"{'aug FF':>6} {'aug EK':>6} | {'greedy %':>8}")
        for U in CAP_RANGES:
            seed = 6000
            g = generate(1000, U, seed)
            res, opt = run_config("capacity", *g, w, seed, U)
            q = 100 * res["greedy"][1] / opt
            print(f"{U:>8} | {res['ff_dfs'][0]:>9.1f} {res['edmonds_karp'][0]:>9.1f} | "
                  f"{opt:>8} | {res['ff_dfs'][2]:>6} {res['edmonds_karp'][2]:>6} | {q:>7.1f}%")


if __name__ == "__main__":
    main()
