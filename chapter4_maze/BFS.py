"""WOA7001 Chapter 4: BFS on the Exhibit D cellar maze."""
from collections import deque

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


def bfs(grid):
    """Return (examined order, path). path is None if E is unreachable."""
    start, goal = find(grid, "S"), find(grid, "E")
    queue, parent, order = deque([start]), {start: None}, []
    while queue:
        cell = queue.popleft()
        order.append(cell)
        if cell == goal:
            return order, rebuild(parent, goal)
        for nxt in neighbours(grid, cell):
            if nxt not in parent:          # mark on enqueue: handles cycles
                parent[nxt] = cell
                queue.append(nxt)
    return order, None


if __name__ == "__main__":
    order, path = bfs(MAZE)
    print(f"BFS: examined={len(order)}")
    if path is None:
        print("E is unreachable")
    else:
        print(f"steps={len(path) - 1}")
        print("examined order:", order)
        print("path:", path)