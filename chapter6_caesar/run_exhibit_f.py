"""Run Approach B (Figure 8.1) on Exhibit F and save the results for Section 8.5.

Usage (from the folder that holds this file):
    python run_exhibit_f.py

Reads  : cemc_frequencies.txt, exhibit_f.txt
Writes : results/exhibit_f_scores.csv     all 26 shifts, sorted by score
         results/exhibit_f_plaintext.txt  the reported plaintext(s), formatting preserved
         results/environment.txt          Python version and platform
Python 3, standard library only.
"""

import csv
import os
import platform
import sys

from caesar import EPSILON, caesar_chi_squared, count_letters, decrypt, naive_scores
from inputs import ALPHABET, load_ciphertext, load_frequencies

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")


def main():
    raw, total, p = load_frequencies(os.path.join(HERE, "cemc_frequencies.txt"))
    C = load_ciphertext(os.path.join(HERE, "exhibit_f.txt"))
    cnt, ell = count_letters(C)

    r = caesar_chi_squared(C, p, EPSILON)
    os.makedirs(RESULTS, exist_ok=True)

    # --- environment -------------------------------------------------------
    env = [f"Python {platform.python_version()} ({platform.python_implementation()})",
           f"Platform: {platform.platform()}",
           f"sys.version: {sys.version}"]
    with open(os.path.join(RESULTS, "environment.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(env) + "\n")

    # --- scores CSV, sorted by score (ties by shift) -----------------------
    order = sorted(range(26), key=lambda k: (r.scores[k], k))
    with open(os.path.join(RESULTS, "exhibit_f_scores.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["rank", "shift", "chi_squared", "difference_from_best", "first_line_of_decryption"])
        for rank, k in enumerate(order, start=1):
            w.writerow([rank, k, repr(r.scores[k]), repr(r.scores[k] - r.s1),
                        decrypt(C, k).split("\n")[0]])

    # --- plaintext(s), written exactly (no newline translation) -----------
    with open(os.path.join(RESULTS, "exhibit_f_plaintext.txt"), "w", newline="", encoding="utf-8") as f:
        f.write("\n\n".join(r.plaintexts))

    # --- console report ----------------------------------------------------
    print("=== Exhibit F, Approach B (count-once, Figure 8.1) ===")
    print(env[0])
    print(f"CEMC raw total = {total!r}; proportions normalised to sum {sum(p)!r}")
    print(f"n = {len(C)} characters, l = {ell} letters, eps = {EPSILON}")
    print(f"status = {r.status}   T = {r.T}")
    print(f"k1 = {r.k1}   s1 = {r.s1!r}")
    print(f"k2 = {r.k2}   s2 = {r.s2!r}")
    print(f"gap = s2 - s1 = {r.gap!r}   (s2 / s1 = {r.s2 / r.s1:.3f})")
    print(f"naive_scores == count-once scores (exact): {naive_scores(C, p) == r.scores}")

    print("\nAll 26 scores, sorted:")
    print(" rank shift   chi_squared   first line")
    for rank, k in enumerate(order, start=1):
        print(f" {rank:>4} {k:>5} {r.scores[k]:>13.4f}   {decrypt(C, k).split(chr(10))[0]}")

    # Rare-letter check (Section 8.2.2): the winner's per-letter terms
    o = [cnt[(x + r.k1) % 26] for x in range(26)]
    terms = [(o[i] - ell * p[i]) ** 2 / (ell * p[i]) for i in range(26)]
    print(f"\nWinning reading (k1 = {r.k1}) per-letter terms, largest first:")
    for i in sorted(range(26), key=lambda i: -terms[i])[:6]:
        print(f"  {ALPHABET[i]}: observed {o[i]:>2}, expected {ell * p[i]:6.3f}, term {terms[i]:7.3f}")
    print(f"  J in winning reading: {o[9]}  (J term = {terms[9]:.3f}, "
          f"{100 * terms[9] / r.s1:.1f}% of s1)")

    print("\nReported plaintext(s):")
    for k, text in zip(r.T, r.plaintexts):
        print(f"--- shift {k} ---")
        print(text)
    print("---")
    print(f"\nSaved to {RESULTS}")


if __name__ == "__main__":
    main()
