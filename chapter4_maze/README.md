# Chapter Four: The Hidden Maze

[Back to the main page](../README.md) · Exhibit D · Report Section 6 · Sanidhya Bhagat

> **Status:** the exhibit data is here. The code, tests and raw timings still need to be added.

**Question.** What is the route with the fewest steps from the cellar entrance S to the western exit E?

**Answer.** 98 moves, found by breadth-first search.

## Approaches

| | A: Depth-first search | B: Breadth-first search (selected) |
|---|---|---|
| Moves on Exhibit D | 194 | 98 |
| Cells examined | 269 | 311 |
| Guarantee | A valid route, if one exists | The fewest moves, when every move costs the same |

## Files

| File | Purpose |
|---|---|
| `exhibit_d.txt` | The 21 × 31 map: `#` is a wall, `.` is open floor, S = (1, 29) and E = (19, 1) |

Coordinates are (row, column) from (0, 0) in the upper-left corner. Neighbours are examined up, right, down, left.

**To add:** the BFS, DFS, Dijkstra and A* code, the checks in Section 6.6, the experiment (seeds 11, 22 and 33),
the full list of route coordinates, and the raw timings behind Table 6.3.
