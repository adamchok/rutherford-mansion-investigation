from pathlib import Path
from heapq import heappush, heappop
from math import inf
from random import Random
from statistics import median
from time import perf_counter_ns
import platform

SIZES = (100, 500, 1000)
SEEDS = range(7001, 7006)
REPEATS = 5

def environment():
    cpu = platform.processor() or platform.machine()
    info = Path("/proc/cpuinfo")
    if info.exists():
        for line in info.read_text().splitlines():
            if line.startswith("model name"):
                cpu = line.split(":", 1)[1].strip()
                break
    return dict(runtime=platform.python_implementation(), python=platform.python_version(),
                system=platform.system(), kernel=platform.release(), machine=platform.machine(),
                processor=cpu, timer="time.perf_counter_ns", repeats=REPEATS,
                seeds=list(SEEDS), vertices=list(SIZES), edges_per_vertex_ratio=3)

env = environment()
print(env["runtime"], env["python"], "on", env["system"], env["machine"], env["processor"])

# %% Graph
START, GOAL = "Master Bath", "Gate"
EXHIBIT = [
    ("Master Bath", "Bedroom", 1), ("Bedroom", "Stairs", 2),
    ("Stairs", "Hall", 2), ("Hall", "Gate", 8),
    ("Bedroom", "Library", 4), ("Library", "Passage", 2),
    ("Passage", "Gate", 2), ("Library", "Hall", 3),
    ("Hall", "Kitchen", 1), ("Kitchen", "Gate", 12),
]

def build_graph(edges, vertices=()):
    """Positive, undirected, simple graph. Use comparable vertex labels of one type."""
    adj = {v: {} for v in vertices}
    for u, v, w in edges:
        if u == v or w <= 0 or v in adj.get(u, {}):
            raise ValueError("Expected positive weights, distinct endpoints and unique links")
        adj.setdefault(u, {})[v] = w
        adj.setdefault(v, {})[u] = w
    arcs = [(u, v, w) for u in adj for v, w in adj[u].items()]
    return adj, arcs

mansion, links = build_graph(EXHIBIT)
assert len(mansion) == 8 and len(links) == 20
print(len(mansion), "locations and", len(links) // 2, "two-way links")
print("From Hall, walking times in seconds are", mansion["Hall"])

# %% Hurried
def hurried(adj, start, goal):
    """Report the partial walk, elapsed time and success even on a dead end."""
    walk, seen, elapsed = [start], {start}, 0
    while walk[-1] != goal:
        options = [(w, v) for v, w in adj[walk[-1]].items() if v not in seen]
        if not options:
            return walk, elapsed, False
        weight, next_room = min(options)  # Seconds first, then alphabetical destination.
        walk.append(next_room)
        seen.add(next_room)
        elapsed += weight
    return walk, elapsed, True

walk, elapsed, reached = hurried(mansion, START, GOAL)
print(" → ".join(walk))
print(elapsed, "seconds" if reached else "seconds before getting stuck")

# %% Dijkstra
def dijkstra(adj, source):
    """Compute all distances from source. A new entry supersedes an older estimate."""
    dist = dict.fromkeys(adj, inf)
    dist[source] = 0
    parent = {}
    heap = [(0, source)]
    while heap:
        cost, u = heappop(heap)
        if cost != dist[u]:
            continue  # A shorter path to u has already replaced this entry.
        for v, weight in adj[u].items():
            candidate = cost + weight
            if candidate < dist[v]:
                dist[v] = candidate
                parent[v] = u
                heappush(heap, (candidate, v))
    return dist, parent

def route(result, source, goal):
    dist, parent = result
    if dist[goal] == inf:
        return [], inf
    way = [goal]
    while way[-1] != source:
        way.append(parent[way[-1]])
    return way[::-1], dist[goal]

# %% Bellman
def bellman_ford(vertices, arcs, source):
    """Positive inputs are checked in build_graph, so no negative cycle is possible."""
    dist = dict.fromkeys(vertices, inf)
    dist[source] = 0
    parent = {}
    for _ in range(len(vertices) - 1):
        changed = False
        for u, v, weight in arcs:
            candidate = dist[u] + weight
            if candidate < dist[v]:
                dist[v] = candidate
                parent[v] = u
                changed = True
        if not changed:
            break
    return dist, parent

result_a = dijkstra(mansion, START)
result_b = bellman_ford(mansion, links, START)
assert result_a[0] == result_b[0]
best, best_time = route(result_a, START, GOAL)
for method, result in [("Dijkstra", result_a), ("Bellman–Ford", result_b)]:
    path, seconds = route(result, START, GOAL)
    print(method, "→", seconds, "seconds")
    print(" → ".join(path))
print("Travel time difference", elapsed - best_time, "seconds")
for node, cost in sorted(result_a[0].items(), key=lambda item: (item[1], item[0])):
    print(f"{node:<13} {cost:>2} s    via {result_a[1].get(node, 'start')}")

# %% Enumeration
def all_routes(adj, goal, path, cost=0):
    """Depth-first enumeration is practical for the eight-room exhibit only."""
    if path[-1] == goal:
        yield cost, path
        return
    for v, weight in adj[path[-1]].items():
        if v not in path:
            yield from all_routes(adj, goal, path + [v], cost + weight)

routes = sorted(all_routes(mansion, GOAL, [START]))
assert [cost for cost, path in routes] == [9, 12, 13, 16, 18, 21]
assert routes[0] == (best_time, best) == (9, [START, "Bedroom", "Library", "Passage", GOAL])
assert reached and elapsed == 18 and (elapsed, walk) in routes
for cost, path in routes:
    print(f"{cost:2} seconds   " + " → ".join(path))

# %% Checks
def certificate(adj, source, result):
    """For positive weights, parent costs strictly decrease back to the source."""
    dist, parent = result
    assert set(dist) == set(adj) and dist[source] == 0 and source not in parent
    for u in adj:
        if u != source and dist[u] < inf:
            p = parent[u]
            assert dist[p] < dist[u] and dist[p] + adj[p][u] == dist[u]
        for v, weight in adj[u].items():
            assert dist[v] <= dist[u] + weight

def test_cases():
    # Insertion order favours B, but the alphabetical rule selects the dead end A.
    test, arcs = build_graph([("S", "B", 1), ("S", "A", 1), ("B", "T", 2)], ["X"])
    assert hurried(test, "S", "T") == (["S", "A"], 1, False)
    assert hurried(test, "S", "S") == (["S"], 0, True)
    for answer in (dijkstra(test, "S"), bellman_ford(test, arcs, "S")):
        certificate(test, "S", answer)
        assert route(answer, "S", "T") == (["S", "B", "T"], 3)
        assert route(answer, "S", "X") == ([], inf)
        assert route(answer, "S", "S") == (["S"], 0)
    # Two different paths may have the same optimal cost.
    diamond, edges = build_graph([(0, 1, 1), (0, 2, 1), (1, 3, 2), (2, 3, 2)])
    for answer in (dijkstra(diamond, 0), bellman_ford(diamond, edges, 0)):
        certificate(diamond, 0, answer)
        assert route(answer, 0, 3)[1] == 3

test_cases()
for answer in (result_a, result_b):
    certificate(mansion, START, answer)
print("Passed the exhibit, alphabetical tie, dead end, unreachable goal,")
print("identical endpoints and equal-cost route checks.")

# %% Generator
def synthetic_graph(n, seed):
    """A random tree ensures connectivity. Fill to 3n distinct undirected edges."""
    rng = Random(seed)
    edges = [(rng.randrange(v), v, rng.randint(1, 12)) for v in range(1, n)]
    seen = {(u, v) for u, v, w in edges}
    while len(edges) < 3 * n:
        u, v = sorted(rng.sample(range(n), 2))
        if (u, v) not in seen:
            edges.append((u, v, rng.randint(1, 12)))
            seen.add((u, v))
    rng.shuffle(edges)
    return edges

# %% Benchmark
def experiment():
    raw = []
    for n in SIZES:
        for seed in SEEDS:
            edges = synthetic_graph(n, seed)
            adj, arcs = build_graph(edges, range(n))
            methods = [("A", dijkstra, (adj, 0)), ("B", bellman_ford, (adj, arcs, 0))]
            reference = dijkstra(adj, 0)
            certificate(adj, 0, reference)
            assert bellman_ford(adj, arcs, 0)[0] == reference[0]  # Also warms B.
            for trial in range(1, REPEATS + 1):
                order = methods if (trial + seed) % 2 == 0 else methods[::-1]
                for position, (name, solver, args) in enumerate(order, 1):
                    start_ns = perf_counter_ns()
                    answer = solver(*args)
                    duration = perf_counter_ns() - start_ns
                    certificate(adj, 0, answer)
                    assert answer[0] == reference[0]
                    raw.append((n, len(edges), seed, trial, position, name,
                                duration, answer[0][n-1], True))
                    del answer
    return raw

raw = experiment()
print(len(raw), "timed calls with distance and predecessor checks.")

# %% Results
def summarise(raw):
    summary = []
    for n in SIZES:
        records = [row for row in raw if row[0] == n]
        times = [[r[6] / 1e6 for r in records if r[5] == method] for method in ("A", "B")]
        assert all(len(t) == len(SEEDS) * REPEATS for t in times)
        passed = sum(row[-1] for row in records)
        summary.append((n, 3*n, median(times[0]), median(times[1]), passed, len(records)))
    return summary

summary = summarise(raw)
print("Vertices    Edges    Dijkstra (ms)    Bellman–Ford (ms)    Verified calls")
for n, m, a, b, passed, count in summary:
    print(f"{n:8} {m:8} {a:16.3f} {b:20.3f}    {passed}/{count}")
print("A is Dijkstra. B is Bellman–Ford. Each median pools 25 calls.")

# %% Save (added for the repository; everything above is unchanged)
if __name__ == "__main__":
    import csv
    import json
    out = Path(__file__).resolve().parent / "results"
    out.mkdir(exist_ok=True)
    with open(out / "raw_timings.csv", "w", newline="") as fh:
        rows = csv.writer(fh, lineterminator="\n")
        rows.writerow(["vertices", "edges", "seed", "trial", "position", "method",
                       "nanoseconds", "distance_to_last_vertex", "verified"])
        rows.writerows(raw)
    with open(out / "summary.csv", "w", newline="") as fh:
        rows = csv.writer(fh, lineterminator="\n")
        rows.writerow(["vertices", "edges", "dijkstra_median_ms", "bellman_ford_median_ms",
                       "verified", "calls"])
        rows.writerows(summary)
    (out / "environment.json").write_text(json.dumps(env, indent=2) + "\n")
