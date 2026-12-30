"""The six cases in Table 4.3, for both approaches, and a random check.

Run: python -m unittest -v test_footage
"""
import os
import random
import unittest

from chapter2_approaches_implementation import divide_and_conquer, linear_scan

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "exhibit_b.txt"), encoding="ascii") as fh:
    EXHIBIT_B = [int(x) for line in fh for x in line.strip().split(",")]


def try_every_interval(A):
    """Slow but obvious: the earliest longest interval with no 0 in it."""
    best = (0, -1, -1)
    for i in range(len(A)):
        for j in range(i, len(A)):
            if all(A[i:j + 1]) and j - i + 1 > best[0]:
                best = (j - i + 1, i, j)
    return best


class Footage(unittest.TestCase):
    CASES = {
        "empty array": ([], (0, -1, -1)),
        "all zeros": ([0, 0, 0], (0, -1, -1)),
        "all ones": ([1, 1, 1], (3, 0, 2)),
        "single element": ([1], (1, 0, 0)),
        "equal intervals": ([1, 1, 0, 1, 1], (2, 0, 1)),
        "Exhibit B": (EXHIBIT_B, (8, 80, 87)),
    }

    def test_table_4_3(self):
        for name, (A, expected) in self.CASES.items():
            for method in (linear_scan, divide_and_conquer):
                with self.subTest(case=name, method=method.__name__):
                    self.assertEqual(method(A), expected)

    def test_exhibit_b_has_one_longest_interval(self):
        text = "".join(map(str, EXHIBIT_B))
        self.assertEqual(len(EXHIBIT_B), 100)
        self.assertEqual(max(map(len, text.split("0"))), 8)
        self.assertEqual(text.count("1" * 8), 1)

    def test_random_arrays(self):
        rng = random.Random(35)
        for _ in range(500):
            A = [rng.randint(0, 1) for _ in range(rng.randint(0, 25))]
            expected = try_every_interval(A)
            self.assertEqual(linear_scan(A), expected)
            self.assertEqual(divide_and_conquer(A), expected)


if __name__ == "__main__":
    unittest.main()
