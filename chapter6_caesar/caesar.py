"""Approach B for Chapter Six (Exhibit F): count-once brute-force search over all
26 Caesar shifts with chi-squared scoring, plus the naive reference version.

Implements Figure 8.1 of the WOA7001 Group 3 report, Section 8.3.
Comments of the form "Fig 8.1 <PROCEDURE> line N" point to the pseudocode.
Python 3, standard library only. No file reading and no printing here, so the
tests and the timing experiment in Section 8.4 can import these functions directly.
"""

from dataclasses import dataclass

SIGMA = 26       # alphabet size sigma; Figure 8.1 writes 26 for sigma
EPSILON = 1e-9   # tie tolerance epsilon used in the report (Section 8.3)


@dataclass
class Result:
    """The nine return fields of Fig 8.1 CAESAR-CHI-SQUARED line 21, in order.

    When C has no letters (line 3): status = "UNDETERMINED", plaintexts = [C],
    T = [], scores = [], and k1, k2, s1, s2, gap are None.
    """
    status: str        # "UNIQUE", "TIE" or "UNDETERMINED"
    T: list            # reported shift(s): k1 first, then other tied shifts ascending
    plaintexts: list   # DECRYPT(C, k) for each k in T, same order as T
    k1: object         # best shift (smallest shift among the lowest scores)
    k2: object         # runner-up shift (best among shifts other than k1)
    s1: object         # scores[k1]
    s2: object         # scores[k2]
    gap: object        # s2 - s1
    scores: list       # scores[k] for k = 0..25


def decrypt(C, k):
    """Fig 8.1 DECRYPT(C, k): undo a Caesar shift of k.

    Only ASCII A-Z and a-z are letters (Section 8.1). Each letter at
    position y (A = 0) becomes the letter at (y - k) mod 26 in the same case.
    Every other character (space, punctuation, line break, digit, accented
    letter) is copied through unchanged.
    """
    out = []                                   # growable array (Section 8.3 assumption)
    for ch in C:                               # Fig 8.1 DECRYPT line 1: each character, in order
        if "A" <= ch <= "Z":                   # line 2: a letter, upper case
            y = ord(ch) - ord("A")             #   its position y, A = 0
            out.append(chr((y - k) % SIGMA + ord("A")))   # line 3: (y - k) mod 26, same case
        elif "a" <= ch <= "z":                 # line 2: a letter, lower case
            y = ord(ch) - ord("a")
            out.append(chr((y - k) % SIGMA + ord("a")))   # line 3
        else:
            out.append(ch)                     # line 4: output ch unchanged
    return "".join(out)


def score(o, ell, p):
    """Fig 8.1 SCORE(o, l, p): Pearson chi-squared of observed letter counts
    o[0..25] against expected counts l * p[i].

    o   : observed count of each letter A..Z in the candidate
    ell : number of letters (l in the report; 'l' alone is easy to misread as 1)
    p   : English letter proportions, each > 0, summing to 1
    Lower score = closer to English.
    """
    s = 0.0                                    # Fig 8.1 SCORE line 1
    for i in range(SIGMA):                     # line 2: i = 0 .. 25
        e = ell * p[i]                         # line 3: expected count of letter i
        s = s + (o[i] - e) * (o[i] - e) / e    # line 4: add (o - e)^2 / e
    return s                                   # line 5


def count_letters(text):
    """Letter counts of text, case ignored, ASCII A-Z/a-z only.

    Returns (cnt, ell): cnt[0..25] for A..Z, and ell = total number of letters.
    Used by Fig 8.1 CAESAR-CHI-SQUARED line 1 and NAIVE-SCORES line 3.
    """
    cnt = [0] * SIGMA
    ell = 0
    for ch in text:
        if "A" <= ch <= "Z":
            cnt[ord(ch) - ord("A")] += 1
            ell += 1
        elif "a" <= ch <= "z":
            cnt[ord(ch) - ord("a")] += 1
            ell += 1
    return cnt, ell


def caesar_chi_squared(C, p, eps=EPSILON):
    """Fig 8.1 CAESAR-CHI-SQUARED(C, p, eps): count-once Approach B.

    C   : ciphertext (any string)
    p   : 26 English letter proportions, each > 0 (normalised to sum to 1)
    eps : tie tolerance, eps >= 0 (report uses 1e-9)
    Returns a Result with the nine fields of line 21.
    """
    cnt, ell = count_letters(C)                # Fig 8.1 line 1: cnt[0..25] and l, one pass over C

    if ell == 0:                               # line 2: no letters, nothing to score
        return Result(status="UNDETERMINED", T=[], plaintexts=[C],   # line 3
                      k1=None, k2=None, s1=None, s2=None, gap=None, scores=[])

    scores = [0.0] * SIGMA
    for k in range(SIGMA):                     # line 4: score every shift k = 0..25
        o = [0] * SIGMA
        for x in range(SIGMA):                 # line 5
            o[x] = cnt[(x + k) % SIGMA]        # line 6: counts of decrypt(C, k), by rotation
        scores[k] = score(o, ell, p)           # line 7

    k1 = 0                                     # line 8: find the best shift
    for k in range(1, SIGMA):                  # line 9: k = 1..25
        if scores[k] < scores[k1]:             # line 10: strict <, so a tie keeps the smaller shift
            k1 = k                             # line 11

    k2 = None                                  # line 12: find the runner-up, skipping k1
    for k in range(SIGMA):                     # line 13: k = 0..25
        if k != k1 and (k2 is None or scores[k] < scores[k2]):   # line 14
            k2 = k                             # line 15

    s1 = scores[k1]; s2 = scores[k2]; gap = s2 - s1   # line 16
    tau = s1 + eps * max(1, s1)                # line 17: tie threshold

    T = [k1] + [k for k in range(SIGMA)        # line 18: k1 first, then every other
                if k != k1 and scores[k] <= tau]   #   shift with score <= tau, ascending
    status = "UNIQUE" if len(T) == 1 else "TIE"    # line 19
    plaintexts = [decrypt(C, k) for k in T]    # line 20

    return Result(status, T, plaintexts, k1, k2, s1, s2, gap, scores)   # line 21


def naive_scores(C, p):
    """Fig 8.1 NAIVE-SCORES(C, p): reference version, used only for testing.

    Decrypts and recounts the whole message for every shift.
    Precondition (Figure 8.1): C contains at least one letter.
    """
    if count_letters(C)[1] == 0:               # enforce the stated precondition
        raise ValueError("NAIVE-SCORES requires C to contain at least one letter")
    scores_naive = [0.0] * SIGMA
    for k in range(SIGMA):                     # Fig 8.1 NAIVE-SCORES line 1
        P = decrypt(C, k)                      # line 2: decrypt the whole message
        o, ell_P = count_letters(P)            # line 3: counts and letter total of P
        scores_naive[k] = score(o, ell_P, p)   # line 4
    return scores_naive                        # line 5
