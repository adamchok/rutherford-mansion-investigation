"""Section 3.6 tests for vault.py (Figure 3.1).

Run from this folder:
    python -m unittest -v test_vault

Python 3, standard library only.
"""

import unittest

from vault import MOD, fib_loop, fib_recursive, vault_code

# Copied from the OEIS table for A000045, not calculated by vault.py.
# https://oeis.org/A000045/b000045.txt
OEIS = {
    0: 0,
    1: 1,
    2: 1,
    10: 55,
    11: 89,
    13: 233,
    30: 832040,
    43: 433494437,                 # largest possible a or b
    79: 14472334024676221,         # first value a float cannot store exactly
    100: 354224848179261915075,
}

# Hand trace of the loop: (i, prev, curr, new).
HAND_TRACE = [
    (2, 0, 1, 1), (3, 1, 1, 2), (4, 1, 2, 3),
    (5, 2, 3, 5), (6, 3, 5, 8), (7, 5, 8, 13),
    (8, 8, 13, 21), (9, 13, 21, 34), (10, 21, 34, 55),
]

# Codes worked out by hand: (a, b, n, code).
HAND_CODES = [
    (13, 11, 10, "140535"),        # the exhibit
    (13, 11, 9, "705058"),         # the other reading
    (13, 11, 0, "000000"),         # n = 0
    (13, 11, 1, "020737"),         # n = 1 and padding
    (13, 13, 10, "985895"),        # a = b
    (13, 11, 14, "817849"),        # n is the largest
]


class TestSequence(unittest.TestCase):
    def test_hand_trace_matches_loop(self):
        for i, prev, curr, new in HAND_TRACE:
            with self.subTest(i=i):
                self.assertEqual(
                    (prev, curr, new),
                    (fib_loop(i - 2), fib_loop(i - 1), fib_loop(i)))

    def test_a_and_b_agree_0_to_30(self):
        for m in range(31):
            with self.subTest(m=m):
                self.assertEqual(fib_recursive(m), fib_loop(m))

    def test_loop_matches_oeis(self):
        for m, value in OEIS.items():
            with self.subTest(m=m):
                self.assertEqual(fib_loop(m), value)

    def test_recursion_matches_oeis_up_to_30(self):
        for m, value in OEIS.items():
            if m <= 30:
                with self.subTest(m=m):
                    self.assertEqual(fib_recursive(m), value)

    def test_f79_needs_exact_integers(self):
        self.assertNotEqual(int(float(OEIS[79])), OEIS[79])

    def test_negative_m_rejected(self):
        for function in (fib_recursive, fib_loop):
            with self.subTest(function=function.__name__):
                with self.assertRaises(ValueError):
                    function(-1)


class TestVaultCode(unittest.TestCase):
    def test_hand_worked_codes(self):
        for a, b, n, code in HAND_CODES:
            with self.subTest(a=a, b=b, n=n):
                self.assertEqual(vault_code(a, b, n), code)

    def test_n_equal_to_a_or_b(self):
        for n in (11, 13):
            exact = 233 * 89 * OEIS[n]
            self.assertEqual(vault_code(13, 11, n), str(exact)[-6:])

    def test_dropping_digits_matches_exact_arithmetic(self):
        """Every a and b from 2 to 43, with n = 0 to 60, 100, 1000 and 2000."""
        positions = [*range(61), 100, 1000, 2000]
        exact = {m: fib_loop(m) for m in positions}
        checked = 0
        for a in range(2, 44):
            for b in range(2, 44):
                for n in positions:
                    # Last six characters of the full product, so no mod is used.
                    full = str(exact[a] * exact[b] * exact[n])
                    if vault_code(a, b, n) != full.zfill(6)[-6:]:
                        self.fail(f"wrong code for a={a}, b={b}, n={n}")
                    checked += 1
        self.assertEqual(checked, 42 * 42 * 64)    # 112,896 combinations

    def test_result_is_six_digit_string(self):
        for n in (0, 1, 10, 1000):
            code = vault_code(13, 11, n)
            self.assertIsInstance(code, str)
            self.assertRegex(code, r"\A[0-9]{6}\Z")

    def test_invalid_inputs_rejected(self):
        for a, b, n in [(1, 11, 10), (44, 11, 10), (13, 1, 10),
                        (13, 44, 10), (13, 11, -1)]:
            with self.subTest(a=a, b=b, n=n):
                with self.assertRaises(ValueError):
                    vault_code(a, b, n)


if __name__ == "__main__":
    unittest.main()
