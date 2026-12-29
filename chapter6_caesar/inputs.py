"""Input loading for Chapter 6 (Exhibit F), WOA7001 group report Section 8.

Two inputs, both read from files so nothing is typed into the code:
  * cemc_frequencies.txt : the 26 CEMC (2022) English letter percentages
  * exhibit_f.txt        : the Exhibit F ciphertext copied from page 10 of the brief

Python 3, standard library only.
"""

import math

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"   # position 0..25, A = 0 (brief, Ch. 6)


def load_frequencies(path):
    """Read the CEMC percentages and return (raw, total, p).

    raw   : list of 26 percentages in A..Z order, exactly as typed in the file
    total : sum of raw (the report states 100.3)
    p     : raw[i] / total, so the 26 proportions sum to 1 (Section 8.4);
            this is the p[0..25] that Figure 8.1 takes as input

    File format: lines starting with '#' and blank lines are ignored;
    every other line is "<LETTER> <PERCENT>".
    Raises ValueError if a letter is missing, repeated, not A-Z,
    or has a value that is not a finite positive number
    (Figure 8.1 needs every p[i] > 0).
    """
    values = {}
    with open(path, encoding="utf-8") as f:
        for line_no, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split()
            if len(parts) != 2:
                raise ValueError(f"line {line_no}: expected '<LETTER> <PERCENT>', got {line!r}")
            letter = parts[0].upper()
            try:
                number = float(parts[1])
            except ValueError:
                raise ValueError(f"line {line_no}: {parts[1]!r} is not a number "
                                 f"(use a full stop as the decimal point, e.g. 8.2)") from None
            if letter not in ALPHABET or len(letter) != 1:
                raise ValueError(f"line {line_no}: {parts[0]!r} is not a letter A-Z")
            if letter in values:
                raise ValueError(f"line {line_no}: letter {letter} appears twice")
            if not math.isfinite(number):
                raise ValueError(f"line {line_no}: {letter} = {parts[1]!r} is not a finite number")
            if not number > 0:
                raise ValueError(f"line {line_no}: {letter} = {number} is not positive")
            values[letter] = number

    missing = [c for c in ALPHABET if c not in values]
    if missing:
        raise ValueError(f"missing letters: {''.join(missing)}")

    raw = [values[c] for c in ALPHABET]
    total = sum(raw)
    p = [v / total for v in raw]
    return raw, total, p


def load_ciphertext(path):
    """Return the file's text exactly as stored.

    newline="" turns off Python's line-ending translation, so the string
    contains exactly the characters in the file (no '\\r' added or removed
    on Windows vs Colab/Linux). Nothing is stripped.
    """
    with open(path, encoding="utf-8", newline="") as f:
        return f.read()
