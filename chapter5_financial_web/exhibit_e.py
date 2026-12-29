"""Solve Exhibit E and print the trace, allocation, cut and checks.

Run: python3 exhibit_e.py
"""
from itertools import permutations

from maxflow import (edmonds_karp, ford_fulkerson_dfs, naive_greedy,
                     check_feasible, cut_capacity, brute_force_min_cuts)

NAMES = ["Central Bank", "Avery Morgan", "Benjamin Carter", "Charlotte Dawson",
         "Jordan Sinclair", "William Fletcher", "Lucas Reed"]
SHORT = ["CB", "AM", "BC", "CD", "JS", "WF", "LR"]
ID = {name: i for i, name in enumerate(NAMES)}

EXHIBIT_E = [  # (source, receiver, capacity) exactly as listed in the brief
    ("Central Bank", "Avery Morgan", 10),
    ("Central Bank", "Benjamin Carter", 15),
    ("Avery Morgan", "Charlotte Dawson", 10),
    ("Benjamin Carter", "Charlotte Dawson", 5),
    ("Benjamin Carter", "Jordan Sinclair", 15),
    ("Charlotte Dawson", "William Fletcher", 15),
    ("Jordan Sinclair", "William Fletcher", 10),
    ("William Fletcher", "Lucas Reed", 20),
]
N = len(NAMES)
S, T = ID["Central Bank"], ID["Lucas Reed"]
EDGES = [(ID[u], ID[v], c) for u, v, c in EXHIBIT_E]


def path_str(nodes):
    return " -> ".join(SHORT[v] for v in nodes)


def main():
    trace = []
    r = edmonds_karp(N, EDGES, S, T, trace)
    print("Edmonds-Karp augmenting paths")
    running = 0
    for k, (nodes, b, _) in enumerate(trace, 1):
        running += b
        print(f"  {k}. {path_str(nodes):<28} bottleneck {b:>2}   total {running}")
    print(f"\nMaximum flow = {r['value']}\n")

    print(f"{'Source':<18}{'Receiver':<18}{'Flow':>5}{'Cap':>5}  Saturated")
    for (u, v, c), f in zip(EDGES, r["flows"]):
        print(f"{NAMES[u]:<18}{NAMES[v]:<18}{f:>5}{c:>5}  {'yes' if f == c else ''}")

    value = check_feasible(N, EDGES, r["flows"], S, T)
    print(f"\nFeasibility check passed (capacities and conservation); value {value}")
    for v in range(N):
        if v in (S, T):
            continue
        fin = sum(f for (a, b, _), f in zip(EDGES, r["flows"]) if b == v)
        fout = sum(f for (a, b, _), f in zip(EDGES, r["flows"]) if a == v)
        print(f"  {NAMES[v]:<18} in {fin:>2}  out {fout:>2}")

    cut_S = r["cut_S"]
    crossing = [(NAMES[u], NAMES[v], c) for u, v, c in EDGES
                if u in cut_S and v not in cut_S]
    print("\nResidual-reachable set S =", sorted(SHORT[v] for v in cut_S))
    print("Edges S -> T:", crossing, " capacity", cut_capacity(EDGES, cut_S))

    best, sets = brute_force_min_cuts(N, EDGES, S, T)
    print(f"\nBrute force over all {2 ** (N - 2)} cuts: minimum capacity {best}, "
          f"{len(sets)} minimum cut(s)")
    for st in sets:
        print("  S =", sorted(SHORT[v] for v in st))

    # all other cuts in ascending order (top few) for the report
    from itertools import combinations
    others = [v for v in range(N) if v not in (S, T)]
    allc = []
    for k in range(len(others) + 1):
        for extra in combinations(others, k):
            Sset = {S, *extra}
            allc.append((cut_capacity(EDGES, Sset), sorted(SHORT[v] for v in Sset)))
    allc.sort()
    print("Five smallest cuts:")
    for c, st in allc[:5]:
        print(f"  {c:>3}  S = {st}")

    for name, fn in [("Ford-Fulkerson (DFS)", ford_fulkerson_dfs),
                     ("Naive greedy", naive_greedy)]:
        tr = []
        rr = fn(N, EDGES, S, T, tr)
        print(f"\n{name}: value {rr['value']}, {rr['augmentations']} paths")
        for nodes, b, _ in tr:
            print(f"  {path_str(nodes):<28} +{b}")

    # Does greedy (no undo) ever fall short on THIS exhibit? Try every order
    # of the three source-sink paths, pushing the maximum each time.
    paths = [["CB", "AM", "CD", "WF", "LR"],
             ["CB", "BC", "CD", "WF", "LR"],
             ["CB", "BC", "JS", "WF", "LR"]]
    cap = {(SHORT[u], SHORT[v]): c for u, v, c in EDGES}
    outcomes = set()
    for order in permutations(paths):
        rem = dict(cap)
        total = 0
        for p in order:
            hops = list(zip(p, p[1:]))
            b = min(rem[h] for h in hops)
            for h in hops:
                rem[h] -= b
            total += b
        outcomes.add(total)
    print("\nGreedy totals over all 6 path orders:", sorted(outcomes))


if __name__ == "__main__":
    main()
