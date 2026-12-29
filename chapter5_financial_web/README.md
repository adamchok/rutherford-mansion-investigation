# Chapter Five: The Financial Web

[Back to the main page](../README.md) · Exhibit E · Report Section 7 · Lim Jia Chean

**Question.** What is the largest number of share units that can pass from Central Bank to Lucas Reed?

**Answer.** 20 units. The cut that separates Lucas Reed from every other account also has a capacity of 20, so no
greater amount can pass.

## Approaches

| | A: Greedy path filling | B: Edmonds–Karp (selected) |
|---|---|---|
| Revises earlier choices | No | Yes, through backward edges |
| Time | O(m(n + m)) | O(nm²) |
| Guarantee | A feasible flow only | Maximum flow and minimum cut |

Greedy also reaches 20 on this exhibit, but only 41–53% of the maximum on the larger random networks.

## Run

```bash
pip install networkx                   # used by the tests
python exhibit_e.py                    # trace, allocation, checks and minimum cut
python -m unittest -v test_maxflow     # 12 tests
python experiment.py                   # about 3 to 5 minutes; writes results/raw_results.csv
```

The original [Google Colab notebook](https://colab.research.google.com/drive/1uZ-8Id_rgsBo3dkkHWSdzWQTsikI_mxD?usp=sharing) runs the same steps in a browser.

## Files

| File | Purpose |
|---|---|
| `maxflow.py` | Greedy, Ford–Fulkerson (DFS) and Edmonds–Karp, with feasibility and brute-force checks |
| `exhibit_e.py` | The Exhibit E data and the report output |
| `test_maxflow.py` | Boundary cases, the greedy counterexample and 300 random networks |
| `experiment.py` | Timing experiment: 5 repetitions with fixed seeds |
| `results/colab_recorded_medians.csv` | Medians printed in the shared notebook |

These four Python files were copied from the notebook's code cells. All 12 tests pass, and the flow values and
augmentation counts match the notebook's recorded output.

> **To check:** the notebook's saved medians differ from Table 7.3 in the report, so they come from different
> runs. The flow values are the same. Add the `raw_results.csv` behind the reported table, or update the table.
