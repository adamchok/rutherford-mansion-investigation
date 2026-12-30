# Chapter Two: The Surveillance Glitch

[Back to the main page](../README.md) · Exhibit B · Report Section 4 · How Khai Chuin

**Question.** Which is the longest uninterrupted run of usable seconds in the camera C7 log?

**Answer.** 8 seconds, from index 80 to 87. The last usable second begins at 22:15:27, so the footage runs from
22:15:20 to 22:15:28.

## Approaches

| | A: Divide and conquer | B: Greedy linear scan (selected) |
|---|---|---|
| Time | O(n) | O(n) |
| Extra space | O(log n) | O(1) |

## Run

```bash
python chapter2_approaches_implementation.py   # solve the exhibit with both approaches
python -m unittest -v test_footage             # the six cases in Table 4.3, and 500 random arrays
python chapter2_compare_algorithms.py          # timing experiment, a few seconds; overwrites results/
```

`chapter2_Linear_Scan_Validation.py` is the original check of the linear scan.

## Timing experiment (Section 4.7)

Median of 5 runs, in milliseconds. Both approaches use the same random arrays (seed 35).

| n | A: Divide and conquer | B: Linear scan |
|---:|---:|---:|
| 100 | 0.0582 | 0.0028 |
| 1,000 | 0.6288 | 0.0306 |
| 10,000 | 6.2951 | 0.3225 |

## Files

| File | Purpose |
|---|---|
| `chapter2_approaches_implementation.py` | `linear_scan` (Figure 4.1) and `divide_and_conquer` |
| `chapter2_compare_algorithms.py` | Timing experiment |
| `chapter2_Linear_Scan_Validation.py`, `test_footage.py` | Validation |
| `exhibit_b.txt` | The 100 entries: 1 is a usable second, 0 is a corrupted one. Index 0 is 22:14:00 |
| `results/` | Raw timings, medians and environment |

The timing script was changed to save every run as well as the medians, inside `results/`.

Python 3, standard library only.
