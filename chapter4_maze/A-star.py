"""WOA7001 Chapter 4: A* on the Exhibit D cellar maze."""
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


def astar(grid):
    """Return (examined order, path, peak frontier). Ties on f: smaller h, then first pushed."""
    start, goal = find(grid, "S"), find(grid, "E")

    def h(cell):                                  # Manhattan distance to E
        return abs(cell[0] - goal[0]) + abs(cell[1] - goal[1])

    g, parent, done, order = {start: 0}, {start: None}, set(), []
    heap, tick, peak = [(h(start), h(start), 0, start)], 0, 1   # (f, h, push number, cell)
    while heap:
        cell = heapq.heappop(heap)[-1]
        if cell in done:                          # outdated entry
            continue
        done.add(cell)
        order.append(cell)
        if cell == goal:
            return order, rebuild(parent, goal), peak
        for nxt in neighbours(grid, cell):
            cost = g[cell] + 1
            if cost < g.get(nxt, float("inf")):
                g[nxt], parent[nxt] = cost, cell
                tick += 1
                heapq.heappush(heap, (cost + h(nxt), h(nxt), tick, nxt))
        peak = max(peak, len(heap))
    return order, None, peak


if __name__ == "__main__":
    order, path, peak = astar(MAZE)
    print(f"A*: examined={len(order)} peak_frontier={peak}")
    if path is None:
        print("E is unreachable")
    else:
        print(f"steps={len(path) - 1}")
        print("examined order:", order)
        print("path:", path)