# Chapter Four: The Hidden Maze

[Back to the main page](../README.md) · Exhibit D · Report Section 6 · Sanidhya Bhagat

**Question.** What is the route with the fewest steps from the cellar entrance S to the western exit E?

**Answer.** 98 moves, found by breadth-first search.

## The two officers' proposals

| | Officer 1 | Officer 2 (selected) |
|---|---|---|
| Proposal | Follow each corridor as far as possible | Check nearby junctions first |
| Algorithm | A: Depth-first search | B: Breadth-first search |
| Frontier | Stack (last in, first out) | Queue (first in, first out) |
| Guarantee | A valid route, if one exists | The fewest moves, when every move costs the same |

## Results on Exhibit D

| | DFS | BFS | Dijkstra | A* |
|---|---:|---:|---:|---:|
| Moves | 194 | **98** | 98 | 98 |
| Cells examined, of 311 | 269 | 311 | 311 | 253 |
| Never examined | 42 | 0 | 0 | 58 |

- BFS, Dijkstra and A* return the same route. With equal move costs, Dijkstra also examines cells in the same order as BFS.
- A* orders cells by moves so far plus the Manhattan distance to E. Ties go to the cell closer to E. If ties went to
  the cell added first, it would examine 262 cells and return the same route.
- The maze has 12 independent loops. Each search records visited cells, so no cell is examined twice.
- If the exit is walled off, every search stops after 309 cells and reports that E is unreachable.

## Run

```bash
python BFS.py                       # also DFS.py, Dijkstra.py and A-star.py
python -m unittest -v test_maze     # 9 tests
python experiment_6_7.py            # timing experiment, a few seconds; overwrites its results
```

Each script prints the cells examined, the number of moves, the examined order and the full route.

## Files

| File | Purpose |
|---|---|
| `BFS.py`, `DFS.py`, `Dijkstra.py`, `A-star.py` | One self-contained search each |
| `test_maze.py` | The Section 6.6 checks, including all 1,568 routes that never repeat a cell |
| `experiment_6_7.py` | The Section 6.7 timing and quality experiment |
| `exhibit_d.txt` | The 21 × 31 map: `#` is a wall, `.` is open floor, S = (1, 29) and E = (19, 1) |
| `results/` | The full output of each search, raw timings, summary and environment |

Coordinates are (row, column) from (0, 0) in the upper-left corner. Neighbours are examined up, right, down, left.

## Timing experiment (Section 6.7)

`experiment_6_7.py` times every search on Exhibit D and on three generated mazes (seeds 11, 22 and 33). Median of
5 runs, in milliseconds:

| Maze | Open cells | DFS | BFS | Dijkstra | A* | DFS route ÷ shortest |
|---|---:|---:|---:|---:|---:|---:|
| Exhibit D | 311 | 0.207 | 0.176 | 0.302 | 0.302 | 1.98 |
| 31 × 51 | 766 | 0.367 | 0.381 | 0.657 | 0.736 | 1.75 |
| 61 × 101 | 3,070 | 1.992 | 1.558 | 2.803 | 1.396 | 4.90 |
| 91 × 151 | 6,912 | 4.303 | 4.287 | 7.970 | 9.746 | 4.26 |

BFS, Dijkstra and A* found the shortest route every time.

Python 3, standard library only.
