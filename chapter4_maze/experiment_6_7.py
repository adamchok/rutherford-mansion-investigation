"""Section 6.4 timing and quality experiment for the maze searches.

Times DFS, BFS, Dijkstra and A* on Exhibit D and on three larger mazes. Each
maze is made by a recursive backtracker, and then 5% of the remaining walls
between neighbouring rooms are opened to create loops.

Run: python experiment_6_7.py       (under a minute)
Python 3, standard library only. The mazes depend only on the seeds.
Writes results/raw_timings.csv and results/summary.csv.
"""
import csv
import importlib
import os
import random
import statistics
import time
from collections import deque

BFS = importlib.import_module("BFS")
SEARCH = {
    "DFS": importlib.import_module("DFS").dfs,
    "BFS": BFS.bfs,
    "Dijkstra": importlib.import_module("Dijkstra").dijkstra,
    "A*": importlib.import_module("A-star").astar,
}
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")
MAZES = [(31, 51, 11), (61, 101, 22), (91, 151, 33)]    # rows, columns, seed
RUNS = 5                 # timed runs of each search on each maze
BATCH_SECONDS = 0.05     # a run repeats the search for about this long
LOOPS = 0.05             # share of the remaining walls to open


def generate(rows, cols, seed):
    """Rooms sit at odd coordinates; S is top right and E is bottom left."""
    rng = random.Random(seed)
    grid = [["#"] * cols for _ in range(rows)]
    grid[1][1] = "."
    stack = [(1, 1)]
    while stack:
        r, c = stack[-1]
        closed = [(r + dr, c + dc) for dr, dc in ((-2, 0), (0, 2), (2, 0), (0, -2))
                  if 0 < r + dr < rows and 0 < c + dc < cols and grid[r + dr][c + dc] == "#"]
        if not closed:
            stack.pop()
            continue
        nr, nc = rng.choice(closed)
        grid[(r + nr) // 2][(c + nc) // 2] = grid[nr][nc] = "."
        stack.append((nr, nc))
    walls = [(r, c) for r in range(1, rows - 1) for c in range(1, cols - 1)
             if (r + c) % 2 == 1 and grid[r][c] == "#"]
    for r, c in rng.sample(walls, round(LOOPS * len(walls))):
        grid[r][c] = "."
    grid[1][cols - 2], grid[rows - 2][1] = "S", "E"
    return ["".join(row) for row in grid]


def peak_frontier(grid, use_stack):
    """Largest stack (DFS) or queue (BFS), measured outside the timed runs."""
    start, goal = BFS.find(grid, "S"), BFS.find(grid, "E")
    frontier, seen, peak = deque([start]), set() if use_stack else {start}, 1
    while frontier:
        cell = frontier.pop() if use_stack else frontier.popleft()
        if use_stack:
            if cell in seen:
                continue
            seen.add(cell)
        if cell == goal:
            break
        for nxt in reversed(list(BFS.neighbours(grid, cell))):
            if nxt not in seen:
                if not use_stack:
                    seen.add(nxt)
                frontier.append(nxt)
        peak = max(peak, len(frontier))
    return peak


def time_search(search, grid, calls):
    t0 = time.perf_counter()
    for _ in range(calls):
        search(grid)
    return (time.perf_counter() - t0) / calls * 1000


def main():
    grids = [("Exhibit D", "", BFS.MAZE)]
    grids += [(f"{r} x {c}", seed, generate(r, c, seed)) for r, c, seed in MAZES]
    raw, summary = [], []
    for name, seed, grid in grids:
        open_cells = sum(ch != "#" for row in grid for ch in row)
        found = {s: SEARCH[s](grid)[:2] for s in SEARCH}
        moves = {s: len(path) - 1 for s, (_, path) in found.items()}
        best = moves["BFS"]
        assert moves["Dijkstra"] == moves["A*"] == best
        # Enough calls per run to fill BATCH_SECONDS; also warms each search up.
        calls = {s: max(1, round(BATCH_SECONDS * 1000 / time_search(SEARCH[s], grid, 3)))
                 for s in SEARCH}
        times = {s: [] for s in SEARCH}
        for run in range(1, RUNS + 1):
            for s in SEARCH:                      # the searches take turns
                times[s].append(time_search(SEARCH[s], grid, calls[s]))
                raw.append([name, seed, open_cells, s, run, calls[s], f"{times[s][-1]:.6f}"])
        peaks = {"DFS": peak_frontier(grid, True), "BFS": peak_frontier(grid, False)}
        print(f"\n{name}: {open_cells} open cells, shortest route {best} moves")
        for s in SEARCH:
            median, examined = statistics.median(times[s]), len(found[s][0])
            summary.append([name, seed, open_cells, s, f"{median:.4f}", moves[s],
                            f"{moves[s] / best:.2f}", examined, peaks.get(s, "")])
            print(f"  {s:<9} {median:8.4f} ms   {moves[s]:>5} moves "
                  f"({moves[s] / best:.2f} x)   {examined:>5} examined")

    os.makedirs(OUT, exist_ok=True)
    for filename, header, rows in [
        ("raw_timings.csv", ["maze", "seed", "open_cells", "search", "run",
                             "calls", "ms_per_call"], raw),
        ("summary.csv", ["maze", "seed", "open_cells", "search", "median_ms", "moves",
                         "moves_over_optimum", "examined", "peak_frontier"], summary)]:
        with open(os.path.join(OUT, filename), "w", newline="", encoding="utf-8") as fh:
            csv.writer(fh, lineterminator="\n").writerows([header] + rows)
    print("\nSaved to results/")


if __name__ == "__main__":
    main()
