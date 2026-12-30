"""Section 8.4 tests for caesar.py (Figure 8.1, Approach B).

Run from this folder:
    python -m unittest -v test_caesar

Python 3, standard library only.
"""

import os
import unittest

from caesar import caesar_chi_squared, count_letters, decrypt, naive_scores, score
from inputs import load_ciphertext, load_frequencies

HERE = os.path.dirname(os.path.abspath(__file__))
_, TOTAL, P = load_frequencies(os.path.join(HERE, "cemc_frequencies.txt"))
C = load_ciphertext(os.path.join(HERE, "exhibit_f.txt"))

# Letter counts of Exhibit F, A..Z, from the separate Step 2 script
# (not from caesar.py), used as an independent check of Fig 8.1 line 1.
STEP2_COUNTS = [3, 3, 0, 3, 0, 4, 3, 5, 3, 12, 0, 0, 3, 8,
                1, 1, 4, 2, 7, 9, 1, 0, 5, 1, 4, 2]

EXHIBIT_PLAIN = ("Benjamin,\nI know what you have done. Come clean or I will send "
                 "your bribery evidence to the police.\nVictor")

# Short test messages used for the naive vs count-once comparison.
MESSAGES = ["D edg grj fdq uxq.", "jolly", "B", "Ifmmp, Xpsme!\n2026 café",
            "abcdefghijklmnopqrstuvwxyz", C]


def encrypt(text, k):
    """Brief's convention: cipher position = (plain position + k) mod 26."""
    return decrypt(text, (26 - k) % 26)


class TestInputs(unittest.TestCase):
    def test_frequency_total_and_normalisation(self):
        self.assertAlmostEqual(TOTAL, 100.3, places=10)
        self.assertAlmostEqual(sum(P), 1.0, places=12)
        self.assertTrue(all(x > 0 for x in P))

    def test_line1_counts_match_independent_step2_counts(self):
        cnt, ell = count_letters(C)
        self.assertEqual(cnt, STEP2_COUNTS)
        self.assertEqual(ell, 84)
        self.assertEqual(len(C), 106)


class TestDecrypt(unittest.TestCase):
    def test_shift_zero_returns_input(self):
        self.assertEqual(decrypt("jolly", 0), "jolly")

    def test_wrap_below_a(self):
        self.assertEqual(decrypt("B", 25), "C")       # (1 - 25) mod 26 = 2

    def test_case_and_non_letters_preserved(self):
        self.assertEqual(decrypt("Ifmmp, Xpsme!\n2026 café", 1), "Hello, World!\n2026 bzeé")

    def test_empty_string(self):
        self.assertEqual(decrypt("", 5), "")

    def test_round_trip_every_shift(self):
        for k in range(26):
            self.assertEqual(decrypt(encrypt(EXHIBIT_PLAIN, k), k), EXHIBIT_PLAIN)

    def test_exhibit_plaintext_reencrypts_to_file(self):
        self.assertEqual(encrypt(EXHIBIT_PLAIN, 5), C)


class TestScore(unittest.TestCase):
    def test_perfect_fit_scores_zero(self):
        ell = 1000
        self.assertAlmostEqual(score([ell * x for x in P], ell, P), 0.0, places=9)

    def test_hand_trace_step5(self):
        # "D edg grj fdq uxq." with k = 3, l = 13 (worked trace in Appendix F.6)
        cnt, ell = count_letters("D edg grj fdq uxq.")
        o = [cnt[(x + 3) % 26] for x in range(26)]
        terms = [(o[i] - ell * P[i]) ** 2 / (ell * P[i]) for i in range(26)]
        self.assertAlmostEqual(terms[0], 3.530917, places=6)   # A
        self.assertAlmostEqual(terms[3], 3.734430, places=6)   # D
        self.assertAlmostEqual(terms[4], 1.646062, places=6)   # E, o = 0 so term = e
        r = caesar_chi_squared("D edg grj fdq uxq.", P)
        self.assertAlmostEqual(sum(terms), r.scores[3], places=10)


class TestCaesarChiSquared(unittest.TestCase):
    def test_exhibit_f(self):
        r = caesar_chi_squared(C, P)
        self.assertEqual((r.status, r.T, r.k1, r.k2), ("UNIQUE", [5], 5, 11))
        self.assertEqual(r.plaintexts, [EXHIBIT_PLAIN])
        self.assertAlmostEqual(r.s1, 30.925040505131374, places=9)
        self.assertAlmostEqual(r.gap, 256.33995821908144, places=9)

    def test_naive_equals_count_once_exactly(self):
        for m in MESSAGES:
            self.assertEqual(naive_scores(m, P), caesar_chi_squared(m, P).scores, m)

    def test_recovers_every_shift(self):
        for k in range(26):
            r = caesar_chi_squared(encrypt(EXHIBIT_PLAIN, k), P)
            self.assertEqual((r.status, r.T), ("UNIQUE", [k]))

    def test_short_message_two_readings(self):
        r = caesar_chi_squared("jolly", P)
        self.assertEqual((r.T, r.plaintexts), ([7], ["cheer"]))

    def test_no_letters(self):
        for text in ["", "2026, 10:14 --?"]:
            r = caesar_chi_squared(text, P)
            self.assertEqual((r.status, r.T, r.plaintexts, r.scores), ("UNDETERMINED", [], [text], []))
            self.assertIsNone(r.k1)
            self.assertIsNone(r.gap)
        with self.assertRaises(ValueError):
            naive_scores("2026", P)

    def test_tie_path(self):
        for eps in (1e-9, 0):
            r = caesar_chi_squared("abcdefghijklmnopqrstuvwxyz", P, eps)
            self.assertEqual((r.status, r.T, r.k1, r.k2), ("TIE", list(range(26)), 0, 1))
            self.assertEqual(r.gap, 0.0)


if __name__ == "__main__":
    unittest.main()
