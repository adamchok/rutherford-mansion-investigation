"""WOA7001 Chapter 4: DFS on the Exhibit D cellar maze."""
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


def dfs(grid):
    """Iterative DFS. Return (examined order, path). path is None if E is unreachable."""
    start, goal = find(grid, "S"), find(grid, "E")
    stack, parent, seen, order = [(start, None)], {}, set(), []
    while stack:
        cell, came_from = stack.pop()
        if cell in seen:                   # stale stack entry
            continue
        seen.add(cell)
        parent[cell] = came_from
        order.append(cell)
        if cell == goal:
            return order, rebuild(parent, goal)
        # push in reverse so that "up" is popped first
        for nxt in reversed(list(neighbours(grid, cell))):
            if nxt not in seen:
                stack.append((nxt, cell))
    return order, None


if __name__ == "__main__":
    order, path = dfs(MAZE)
    print(f"DFS: examined={len(order)}")
    if path is None:
        print("E is unreachable")
    else:
        print(f"steps={len(path) - 1}")
        print("examined order:", order)
        print("path:", path)