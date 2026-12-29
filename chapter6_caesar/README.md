# Chapter Six: The Encrypted Note

[Back to the main page](../README.md) · Exhibit F · Report Section 8 · Chok Qi Yang

**Question.** Every letter of a note was shifted by the same number of places. What is the shift?

**Answer.** Shift 5:

```text
Benjamin,
I know what you have done. Come clean or I will send your bribery evidence to the police.
Victor
```

Shift 5 scores 30.93. The runner-up, shift 11, scores 287.26, and a lower score means closer to English.

## Approaches

| | A: Most-frequent letter | B: Brute force with chi-squared (selected) |
|---|---|---|
| Shifts examined | 1 | 26 |
| Time | O(n + σ) | O(n + σ²) |
| Shows doubt | No | Yes, through the gap to the runner-up |

## Run

```bash
python run_exhibit_f.py               # solve the exhibit; writes to results/
python -m unittest -v test_caesar     # 16 tests
python validate_exhibit_f.py          # cast names, rare letters and reading errors
```

Expected summary:

```text
status = UNIQUE   T = [5]
k1 = 5   s1 = 30.925040505131374
k2 = 11   s2 = 287.26499872421283
gap = s2 - s1 = 256.33995821908144
naive_scores == count-once scores (exact): True
```

## Files

| File | Purpose |
|---|---|
| `caesar.py` | The routines of Figure 8.1, plus a naive reference version. Comments give the figure's line numbers |
| `inputs.py` | Reads and checks the ciphertext and letter frequencies |
| `run_exhibit_f.py` | Solves Exhibit F |
| `test_caesar.py` | 16 unit tests |
| `validate_exhibit_f.py` | The Section 8.6 checks, including 1,000 trials at each error level (seed 7001) |
| `exhibit_f.txt` | The ciphertext: 3 lines, 106 characters, 84 letters |
| `cemc_frequencies.txt` | English letter percentages from CEMC (2022) |
| `results/` | All 26 scores, the plaintext, the validation output and the environment |

**To add:** `experiment_8_7.py`, its raw timings and the 600 passages from *Persuasion*, which produced Table 8.4.

<details>
<summary>Using the module from another script</summary>

```python
from inputs import load_frequencies
from caesar import caesar_chi_squared, naive_scores

_, _, p = load_frequencies("cemc_frequencies.txt")
r = caesar_chi_squared("D edg grj fdq uxq.", p)
print(r.status, r.T, r.k1, r.k2)                           # UNIQUE [3] 3 25
print(naive_scores("D edg grj fdq uxq.", p) == r.scores)   # True
```

- `eps=0` reports only exactly equal scores as ties.
- Text with no letters returns `status="UNDETERMINED"`.
- Only ASCII letters are shifted and counted. Everything else is copied unchanged.

</details>

Python 3, standard library only.
