"""Checks from Section 6.6 of the report. Run: python -m unittest -v test_maze"""
import importlib
import os
import unittest

BFS = importlib.import_module("BFS")
DFS = importlib.import_module("DFS")
DIJKSTRA = importlib.import_module("Dijkstra")
ASTAR = importlib.import_module("A-star")      # the hyphen rules out "import"

MODULES = {"BFS": BFS, "DFS": DFS, "Dijkstra": DIJKSTRA, "A*": ASTAR}
SEARCH = {"BFS": BFS.bfs, "DFS": DFS.dfs, "Dijkstra": DIJKSTRA.dijkstra,
          "A*": ASTAR.astar}
MAZE = BFS.MAZE
S, E = BFS.find(MAZE, "S"), BFS.find(MAZE, "E")
OPEN = {(r, c) for r, row in enumerate(MAZE) for c, x in enumerate(row) if x != "#"}


def run(name, grid=MAZE):
    """(examined order, path) for any of the four searches."""
    return SEARCH[name](grid)[:2]


def simple_path_lengths(cell, seen):
    """Length of every route from cell to E that never repeats a cell."""
    if cell == E:
        yield 0
        return
    for nxt in BFS.neighbours(MAZE, cell):
        if nxt not in seen:
            for length in simple_path_lengths(nxt, seen | {nxt}):
                yield length + 1


class ExhibitD(unittest.TestCase):
    def test_every_file_uses_the_exhibit(self):
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "exhibit_d.txt")
        with open(path, encoding="utf-8") as fh:
            exhibit = fh.read().split()
        for name, module in MODULES.items():
            self.assertEqual(module.MAZE, exhibit, name)

    def test_size_of_the_graph(self):
        ends = sum(len(list(BFS.neighbours(MAZE, v))) for v in OPEN)
        self.assertEqual(len(OPEN), 311)
        self.assertEqual(ends // 2, 322)                       # links
        self.assertEqual(ends // 2 - len(OPEN) + 1, 12)        # independent cycles

    def test_moves_and_cells_examined(self):
        expected = {"BFS": (98, 311), "DFS": (194, 269),
                    "Dijkstra": (98, 311), "A*": (98, 253)}
        for name, (moves, examined) in expected.items():
            order, path = run(name)
            self.assertEqual((len(path) - 1, len(order)), (moves, examined), name)
            self.assertEqual(len(order), len(set(order)), name)    # no cell twice

    def test_routes_are_valid(self):
        for name in SEARCH:
            _, path = run(name)
            self.assertEqual((path[0], path[-1]), (S, E), name)
            for (r1, c1), (r2, c2) in zip(path, path[1:]):
                self.assertEqual(abs(r1 - r2) + abs(c1 - c2), 1, name)
                self.assertIn((r2, c2), OPEN, name)

    def test_optimal_searches_agree(self):
        self.assertEqual(run("BFS"), run("Dijkstra"))
        self.assertEqual(run("BFS")[1], run("A*")[1])

    def test_no_shorter_route_exists(self):
        lengths = list(simple_path_lengths(S, frozenset([S])))
        self.assertEqual((len(lengths), min(lengths)), (1568, 98))

    def test_dfs_matches_a_recursive_version(self):
        order, parent = [], {S: None}

        def visit(cell):
            order.append(cell)
            if cell == E:
                return True
            for nxt in DFS.neighbours(MAZE, cell):
                if nxt not in parent:
                    parent[nxt] = cell
                    if visit(nxt):
                        return True
            return False

        self.assertTrue(visit(S))
        self.assertEqual((order, DFS.rebuild(parent, E)), run("DFS"))

    def test_neighbour_checks(self):
        checks = sum(len(list(BFS.neighbours(MAZE, v))) for v in run("BFS")[0] if v != E)
        self.assertEqual(checks, 643)                          # 2 x 322 - 1

    def test_unreachable_exit(self):
        walled = [list(row) for row in MAZE]
        for r, c in BFS.neighbours(MAZE, E):
            walled[r][c] = "#"
        walled = ["".join(row) for row in walled]
        for name in SEARCH:
            order, path = run(name, walled)
            self.assertIsNone(path, name)
            self.assertEqual(len(order), 309, name)


if __name__ == "__main__":
    unittest.main()
