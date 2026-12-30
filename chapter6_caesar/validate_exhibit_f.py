"""Section 8.4 evidence checks on Exhibit F that go beyond the unit tests.

  1. Cast-list cross-check: first line and signature against the cast list.
  2. Approach A on the Section 8.2 counterexample and on Exhibit F.
  3. Rare-letter check: does the ranking change without the J term?
  4. Copying errors: change 1 to 40 of the 84 letters at random (fixed seed)
     and record how often Approach B still returns shift 5.

Run from this folder:
    python validate_exhibit_f.py
Writes results/validation.txt. Python 3, standard library only.
"""

import os
import random

from caesar import caesar_chi_squared, count_letters
from inputs import load_ciphertext, load_frequencies

HERE = os.path.dirname(os.path.abspath(__file__))
SEED = 7001
TRIALS = 1000

# Every name in the cast table of the brief (page 2), first names and surnames.
CAST = ["Victor", "Rutherford", "Eleanor", "Watts", "Anna", "John", "Avery", "Morgan",
        "Benjamin", "Carter", "Charlotte", "Dawson", "Jordan", "Sinclair",
        "William", "Fletcher", "Lucas", "Reed"]


def match_cast_names(word, names):
    """Cross-check (Section 8.4): names of the same length whose letter pairs all give one shift."""
    matches = []
    for name in names:
        if len(name) != len(word):
            continue
        shifts = {(ord(c.upper()) - ord(n.upper())) % 26 for c, n in zip(word, name)}
        if len(shifts) == 1:
            matches.append((name, shifts.pop()))
    return matches


def most_frequent_letter(text):
    """Approach A (Section 8.2): the top ciphertext letter is taken to be E. None on a tie."""
    cnt, _ = count_letters(text)
    top = max(cnt)
    if cnt.count(top) > 1:
        return None
    return (cnt.index(top) - 4) % 26


def mutate(text, m, rng):
    """Replace m distinct letters by a different random letter of the same case."""
    chars = list(text)
    positions = [i for i, ch in enumerate(chars) if ch.isascii() and ch.isalpha()]
    for i in rng.sample(positions, m):
        base = ord("A") if chars[i].isupper() else ord("a")
        old = ord(chars[i]) - base
        new = rng.choice([x for x in range(26) if x != old])
        chars[i] = chr(base + new)
    return "".join(chars)


def main():
    _, _, p = load_frequencies(os.path.join(HERE, "cemc_frequencies.txt"))
    C = load_ciphertext(os.path.join(HERE, "exhibit_f.txt"))
    lines = C.split("\n")
    out = []

    out.append("1. Cross-check against the cast list")
    for label, word in [("first line", lines[0].rstrip(",")), ("signature", lines[-1])]:
        same_len = [n for n in CAST if len(n) == len(word)]
        out.append(f"   {label} {word!r}: {len(same_len)} names of length {len(word)} tested "
                   f"({', '.join(same_len)}), matches = {match_cast_names(word, CAST)}")

    out.append("\n2. Approach A (most-frequent letter) against Approach B (chi-squared)")
    for text in ["D edg grj fdq uxq.", C]:
        r = caesar_chi_squared(text, p)
        out.append(f"   {text.splitlines()[0][:20]!r}: A = {most_frequent_letter(text)}, B = {r.T}")

    out.append("\n3. Rare-letter check: ranking with the J term removed from every score")
    r = caesar_chi_squared(C, p)
    cnt, ell = count_letters(C)
    no_j = []
    for k in range(26):
        o_j = cnt[(9 + k) % 26]
        e_j = ell * p[9]
        no_j.append((r.scores[k] - (o_j - e_j) ** 2 / e_j, k))
    no_j.sort()
    out.append(f"   best = shift {no_j[0][1]} ({no_j[0][0]:.2f}), "
               f"runner-up = shift {no_j[1][1]} ({no_j[1][0]:.2f})")

    out.append(f"\n4. Copying errors (seed {SEED}, {TRIALS} trials per row)")
    rng = random.Random(SEED)
    for m in (1, 2, 5, 10, 20, 30, 40):
        correct, gaps = 0, []
        for _ in range(TRIALS):
            rr = caesar_chi_squared(mutate(C, m, rng), p)
            if rr.T == [5]:
                correct += 1
                gaps.append(rr.gap)
        gaps.sort()
        out.append(f"   {m:>2} letter{'s' if m > 1 else ' '} changed: shift 5 returned in {correct}/{TRIALS}, "
                   f"smallest gap {gaps[0]:.2f}, median gap {gaps[len(gaps) // 2]:.2f}")

    text = "\n".join(out)
    print(text)
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    with open(os.path.join(HERE, "results", "validation.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
