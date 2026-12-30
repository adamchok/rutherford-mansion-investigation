# Chapter Three: The Escape Route

[Back to the main page](../README.md) · Exhibit C · Report Section 5 · Clement Foong Wen Kai

**Question.** If someone always takes the quickest next passage, do they reach Gate as fast as possible?

**Answer.** No.

| Route | Path | Time |
|---|---|---|
| Hurried | Master Bath → Bedroom → Stairs → Hall → Kitchen → Gate | 18 s |
| Fastest | Master Bath → Bedroom → Library → Passage → Gate | 9 s |

## Approaches

| | A: Dijkstra (selected) | B: Bellman–Ford |
|---|---|---|
| Strategy | Greedy graph search | Dynamic programming |
| Time | O((n + m) log m) | O(nm) |
| Needs | Nonnegative weights | No reachable negative cycle |

## Run

```bash
python escape_route.py                     # both routes, all checks and the timing experiment
python -m unittest -v test_escape_route    # 5 tests
```

`escape_route.py` checks itself as it runs and stops if a check fails. It overwrites `results/`.

## Timing experiment (Section 5.4)

Median of 25 calls, in milliseconds: 5 random graphs (seeds 7001–7005), 5 runs each. Every call was verified.

| Vertices | Edges | A: Dijkstra | B: Bellman–Ford |
|---:|---:|---:|---:|
| 100 | 300 | 0.057 | 0.089 |
| 500 | 1,500 | 0.367 | 0.801 |
| 1,000 | 3,000 | 0.749 | 1.798 |

## Files

| File | Purpose |
|---|---|
| `escape_route.py` | The hurried walk, both algorithms, the checks and the experiment |
| `Chapter_3.ipynb` | The original notebook, with figures. Its saved timings come from an earlier run on another machine |
| `test_escape_route.py` | Unit tests of the report's main results |
| `exhibit_c.csv` | The ten two-way connections, with walking times in seconds |
| `results/` | Raw timings, medians and environment |

A final section was added to `escape_route.py` to save its results. The rest is unchanged.

Python 3, standard library only. The notebook also needs `matplotlib`.
