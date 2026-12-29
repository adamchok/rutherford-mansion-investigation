# Chapter Two: The Surveillance Glitch

[Back to the main page](../README.md) · Exhibit B · Report Section 4 · How Khai Chuin

> **Status:** the exhibit data is here. The code, tests and raw timings still need to be added.

**Question.** Which is the longest uninterrupted run of usable seconds in the camera C7 log?

**Answer.** 8 seconds, from index 80 to 87. The last usable second begins at 22:15:27, so the footage runs from
22:15:20 to 22:15:28.

## Approaches

| | A: Divide and conquer | B: Greedy linear scan (selected) |
|---|---|---|
| Time | O(n) | O(n) |
| Extra space | O(log n) | O(1) |

## Files

| File | Purpose |
|---|---|
| `exhibit_b.txt` | The 100 entries: 1 is a usable second, 0 is a corrupted one. Index 0 is 22:14:00 |

**To add:** `longest_usable_footage(A)`, the divide-and-conquer version, the six test cases in Table 4.3, the
timing script with its random seed, and the raw timings behind Table 4.4.
