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
python run_all.py                     # everything below, in order

python run_exhibit_f.py               # solve the exhibit; writes to results/
python -m unittest -v test_caesar     # 16 tests
python validate_exhibit_f.py          # cast names, rare letters and reading errors
python experiment_8_7.py             # timing and accuracy, under a minute; overwrites its results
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
| `run_all.py` | Runs the exhibit, tests, validation and experiment |
| `experiment_8_7.py` | The Section 8.7 timing and accuracy experiment |
| `exhibit_f.txt` | The ciphertext: 3 lines, 106 characters, 84 letters |
| `cemc_frequencies.txt` | English letter percentages from CEMC (2022) |
| `persuasion.txt` | The novel without the Project Gutenberg header and licence |
| `results/` | Scores, plaintext, validation output, experiment data and environments |

## Timing experiment (Section 8.7)

`experiment_8_7.py` encrypts 200 passages of *Persuasion* at each length with random shifts (seed 7001). Each
method is timed 7 times per length, from ciphertext to plaintext. Median per message, in microseconds:

| Letters | A | B | Naive B | A correct | B correct |
|---:|---:|---:|---:|---:|---:|
| 20 | 4.3 | 65.6 | 172.9 | 47 of 200 | 186 of 200 |
| 200 | 44.8 | 111.5 | 1,362.4 | 157 of 200 | 200 of 200 |
| 2,000 | 467.0 | 547.0 | 12,873.2 | 200 of 200 | 200 of 200 |

- A message counts as correct only if the true shift is the single answer.
- The accuracy columns are the same on every machine. The timings are not: these come from the
  same laptop as Chapter One (`results/experiment_environment.txt`).
- At 2,000 letters some passages overlap, because 200 of them are longer than the novel.
- The script also checks that B and naive B give identical scores, and that A is right exactly when E is the only
  most frequent letter.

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
