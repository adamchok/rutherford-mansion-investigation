# Chapter One: The Complex Vault

[Back to the main page](../README.md) · Exhibit A · Report Section 3 · Chok Qi Yang

**Question.** Two birthdays give positions a = 13 and b = 11. Multiply F(a), F(b) and the value of the tenth
mechanism, and keep the last six digits. What is the code?

**Answer.** `140535`, assuming that "the tenth mechanism" means F(10). If it means F(9), the code is `705058`.

## Approaches

| | A: Plain recursion | B: Bottom-up loop (selected) |
|---|---|---|
| Strategy | Direct recursion on overlapping subproblems | Dynamic programming |
| Time for F(m) | O(φ^m) | O(m) |
| Extra space | O(m) | O(1) |
| Additions for the vault | 607 | 12 |

## Run

```bash
python run_exhibit_a.py              # solve the exhibit
python -m unittest -v test_vault     # 11 tests
python time_vault.py                 # timing experiment, about 20 seconds
```

`time_vault.py` overwrites `results/`, which holds the timings used in the report.

## Files

| File | Purpose |
|---|---|
| `vault.py` | `fib_recursive` (A), `fib_loop` (B) and `vault_code` (Figure 3.1) |
| `run_exhibit_a.py` | Solves Exhibit A and prints each step |
| `test_vault.py` | Trace, agreement, published values, edge cases and six-digit checks |
| `time_vault.py` | A against B at m = 10, 20 and 30, and larger runs up to n = 1,000,000 |
| `results/` | Raw timings and environment |

Python 3, standard library only.
