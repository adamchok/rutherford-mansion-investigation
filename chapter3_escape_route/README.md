# Chapter Three: The Escape Route

[Back to the main page](../README.md) · Exhibit C · Report Section 5 · Clement Foong Wen Kai

> **Status:** the exhibit data is here. The code, tests and raw timings still need to be added.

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

## Files

| File | Purpose |
|---|---|
| `exhibit_c.csv` | The ten two-way connections, with walking times in seconds |

**To add:** the hurried walk, Dijkstra and Bellman–Ford code, the tests in Section 5.6, the timing script
(seeds 7001–7005) and the raw timings behind Table 5.4.
