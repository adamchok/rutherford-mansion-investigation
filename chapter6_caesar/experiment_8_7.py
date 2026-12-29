"""Section 8.7 timing and accuracy experiment.

Encrypts 200 passages of Austen's Persuasion at each of 20, 200 and 2,000
letters with random Caesar shifts, then compares three methods, each timed
from ciphertext to plaintext:

  A        most-frequent letter: the top ciphertext letter is taken to be E
  B        count-once brute force with chi-squared scoring (Figure 8.1)
  B_naive  the same search, but decrypting and recounting for every shift

Run: python experiment_8_7.py        (about 30 seconds)
Python 3, standard library only. The passages and shifts depend only on SEED,
so the accuracy results are the same on every machine. The timings are not.

Writes to results/:
  experiment_raw.csv          every timed run
  experiment_summary.csv      the figures in Table 8.4
  experiment_messages.csv     all 600 messages, true shifts and answers
  experiment_environment.txt  machine, Python version and settings
"""
import csv
import os
import platform
import random
import re
import statistics
import sys
import time

from caesar import (SIGMA, EPSILON, caesar_chi_squared, count_letters, decrypt,
                    naive_scores)
from inputs import load_frequencies

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "results")
SEED = 7001
LENGTHS = [20, 200, 2000]    # letters per message; spaces and punctuation are extra
PASSAGES = 200               # messages at each length
RUNS = 7                     # timed runs of each method at each length
E_INDEX = 4                  # position of E when A = 0


# ------------------------------------------------------------ test messages

def load_novel(path):
    """The novel as one line: no chapter headings, no _italic_ marks."""
    with open(path, encoding="ascii") as fh:
        text = fh.read()
    text = re.sub(r"^Chapter \d+$", " ", text, flags=re.M).replace("_", "")
    return " ".join(text.split())


def cut_passages(text, letters, count, rng):
    """`count` passages that start at different random words and stop right
    after the required number of letters (so the last word may be cut)."""
    positions = [i for i, ch in enumerate(text) if ch.isalpha()]
    index_of = {pos: n for n, pos in enumerate(positions)}
    starts = [m.start() for m in re.finditer(r"(?<![A-Za-z'-])[A-Za-z]", text)
              if index_of[m.start()] + letters <= len(positions)]
    return [text[s:positions[index_of[s] + letters - 1] + 1]
            for s in rng.sample(starts, count)]


def encrypt(plaintext, k):
    """Caesar encryption by k: the same as decrypting by -k."""
    return decrypt(plaintext, -k)


# ----------------------------------------------- the three methods compared
# Each returns (list of answers, plaintext or None).

def approach_a(C, p):
    """Take the top letter to be E. A tie for the top letter gives no answer."""
    cnt, _ = count_letters(C)
    top = max(cnt)
    if cnt.count(top) > 1:
        return [], None
    k = (cnt.index(top) - E_INDEX) % SIGMA
    return [k], decrypt(C, k)


def approach_b(C, p):
    r = caesar_chi_squared(C, p)
    return r.T, r.plaintexts[0]


def approach_b_naive(C, p):
    """Same scores and tie rule as approach_b, without the count-once shortcut."""
    scores = naive_scores(C, p)
    best = min(scores)
    limit = best + EPSILON * max(1, best)
    T = [k for k in range(SIGMA) if scores[k] <= limit]
    return T, decrypt(C, scores.index(best))


METHODS = [("A", approach_a), ("B", approach_b), ("B_naive", approach_b_naive)]


# --------------------------------------------------------------- experiment

def time_batch(method, messages, p):
    """Average time per message, in microseconds, over one pass of the batch."""
    t0 = time.perf_counter()
    for C in messages:
        method(C, p)
    return (time.perf_counter() - t0) / len(messages) * 1e6


def check_and_judge(plain, k, C, p):
    """Answers of A and B for one message, after checking the methods agree."""
    ans_a, text_a = approach_a(C, p)
    r = caesar_chi_squared(C, p)
    ans_n, _ = approach_b_naive(C, p)
    assert decrypt(C, k) == plain
    assert naive_scores(C, p) == r.scores and sorted(r.T) == ans_n
    # Theory (Section 8.2.1): A is right exactly when E is the only top letter.
    cnt, _ = count_letters(plain)
    e_is_only_top = cnt[E_INDEX] == max(cnt) and cnt.count(max(cnt)) == 1
    assert (ans_a == [k]) == e_is_only_top
    if ans_a == [k]:
        assert text_a == plain
    return ans_a, r


def write_csv(name, header, rows):
    with open(os.path.join(OUT, name), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def main():
    os.makedirs(OUT, exist_ok=True)
    _, _, p = load_frequencies(os.path.join(HERE, "cemc_frequencies.txt"))
    novel = load_novel(os.path.join(HERE, "persuasion.txt"))
    rng = random.Random(SEED)
    raw, summary, log = [], [], []

    for letters in LENGTHS:
        plains = cut_passages(novel, letters, PASSAGES, rng)
        shifts = [rng.randrange(SIGMA) for _ in plains]
        messages = [encrypt(t, k) for t, k in zip(plains, shifts)]

        # Accuracy: correct only if the true shift is the single answer.
        a_right = a_tie = b_right = b_tie = 0
        wrong_gaps, right_gaps = [], []
        for n, (t, k, C) in enumerate(zip(plains, shifts, messages), 1):
            ans_a, r = check_and_judge(t, k, C, p)
            a_right += ans_a == [k]
            a_tie += not ans_a
            b_ok = r.T == [k]
            b_right += b_ok
            b_tie += len(r.T) > 1
            (right_gaps if b_ok else wrong_gaps).append(r.gap)
            log.append([letters, n, k, ans_a[0] if ans_a else "tie",
                        int(ans_a == [k]), " ".join(map(str, r.T)), int(b_ok),
                        f"{r.gap:.4f}", C])

        # Timing: one untimed warm-up pass, then the methods take turns.
        for _, method in METHODS:
            time_batch(method, messages, p)
        times = {name: [] for name, _ in METHODS}
        for run in range(1, RUNS + 1):
            for name, method in METHODS:
                us = time_batch(method, messages, p)
                times[name].append(us)
                raw.append([letters, name, run, f"{us:.3f}"])
        med = {name: statistics.median(v) for name, v in times.items()}
        chars = statistics.mean(map(len, messages))
        summary.append([letters, f"{chars:.1f}", *(f"{med[m]:.1f}" for m, _ in METHODS),
                        a_right, a_tie, PASSAGES - a_right - a_tie,
                        b_right, b_tie, PASSAGES - b_right - b_tie,
                        f"{max(wrong_gaps):.2f}" if wrong_gaps else "",
                        f"{min(right_gaps):.2f}"])
        print(f"{letters:>5} letters, {chars:7.1f} characters | median us per message: "
              f"A {med['A']:.1f}, B {med['B']:.1f}, naive B {med['B_naive']:.1f}")
        print(f"      correct of {PASSAGES}: A {a_right} ({a_tie} ties, "
              f"{PASSAGES - a_right - a_tie} wrong), B {b_right} ({b_tie} ties)")
        if wrong_gaps:
            print(f"      largest gap when B was wrong: {max(wrong_gaps):.2f}")

    write_csv("experiment_raw.csv", ["letters", "method", "run", "us_per_message"], raw)
    write_csv("experiment_summary.csv",
              ["letters", "mean_characters", "A_median_us", "B_median_us",
               "B_naive_median_us", "A_correct", "A_ties", "A_wrong",
               "B_correct", "B_ties", "B_wrong", "B_largest_gap_when_wrong",
               "B_smallest_gap_when_correct"], summary)
    write_csv("experiment_messages.csv",
              ["letters", "message", "true_shift", "A_answer", "A_correct",
               "B_answer", "B_correct", "B_gap", "ciphertext"], log)
    with open(os.path.join(OUT, "experiment_environment.txt"), "w", encoding="utf-8") as fh:
        fh.write(f"Python {platform.python_version()} ({platform.python_implementation()})\n"
                 f"Platform: {platform.platform()}\n"
                 f"Processor: {platform.processor() or 'not reported'}\n"
                 f"Logical CPUs: {os.cpu_count()}\n"
                 f"sys.version: {sys.version}\n"
                 f"Timer: time.perf_counter\n"
                 f"Seed {SEED}, {PASSAGES} messages per length, {RUNS} timed runs\n")
    print("\nAll agreement checks passed. Saved to results/")


if __name__ == "__main__":
    main()
