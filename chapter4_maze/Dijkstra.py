"""WOA7001 Chapter 4: Dijkstra on the Exhibit D cellar maze."""
import heapq

MAZE = [
    "###############################",
    "#.........#.........#.......#S#",
    "#.#.#######.#.###.#.#.#####.#.#",
    "#.#.....#.........#...#...#...#",
    "#.#.#.#.#.#############.#.#####",
    "#.#.#.#.#.......#...#.........#",
    "#.#.#.#.#.###.#.#.#.#.#.#####.#",
    "#.#.#.#...#...#.#.#.....#.#...#",
    "#.###.#####.###.#.#######.#.###",
    "#...#.........#...#.....#.....#",
    "#.#.#########.#########.#.###.#",
    "#.#.......#.....#.......#...#.#",
    "#.#####.###.#.#.#.#.###.###.#.#",
    "#.#...#.....#.#.....#...#.#.#.#",
    "#.#.#.#######.#.###.#.###.#.#.#",
    "#.#.#.#.....#.#...#.#.....#.#.#",
    "#.#.#.#.###.#.#.###.#.#####.#.#",
    "#...#...#...#...#...#.....#...#",
    "#########.#.#####.###.###.###.#",
    "#E..............#.......#.....#",
    "###############################",
]
MOVES = ((-1, 0), (0, 1), (1, 0), (0, -1))  # up, right, down, left


def find(grid, mark):
    for r, row in enumerate(grid):
        if mark in row:
            return (r, row.index(mark))
    raise ValueError(f"{mark!r} is not in the maze")


def neighbours(grid, cell):
    r, c = cell
    for dr, dc in MOVES:
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(grid) and 0 <= nc < len(grid[nr]) and grid[nr][nc] != "#":
            yield (nr, nc)


def rebuild(parent, goal):
    path = []
    while goal is not None:
        path.append(goal)
        goal = parent[goal]
    return path[::-1]


def dijkstra(grid):
    """Return (examined order, path, peak frontier). Ties: first pushed, first out."""
    start, goal = find(grid, "S"), find(grid, "E")
    dist, parent, done, order = {start: 0}, {start: None}, set(), []
    heap, tick, peak = [(0, 0, start)], 0, 1      # (distance, push number, cell)
    while heap:
        d, _, cell = heapq.heappop(heap)
        if cell in done:                          # outdated entry
            continue
        done.add(cell)
        order.append(cell)
        if cell == goal:
            return order, rebuild(parent, goal), peak
        for nxt in neighbours(grid, cell):
            if d + 1 < dist.get(nxt, float("inf")):
                dist[nxt], parent[nxt] = d + 1, cell
                tick += 1
                heapq.heappush(heap, (d + 1, tick, nxt))
        peak = max(peak, len(heap))
    return order, None, peak


if __name__ == "__main__":
    order, path, peak = dijkstra(MAZE)
    print(f"Dijkstra: examined={len(order)} peak_frontier={peak}")
    if path is None:
        print("E is unreachable")
    else:
        print(f"steps={len(path) - 1}")
        print("examined order:", order)
        print("path:", path)