"""Importing escape_route runs all of its own checks. These tests add the
report's main figures. Run: python -m unittest -v test_escape_route
"""
import csv
import os
import unittest

import escape_route as er

HERE = os.path.dirname(os.path.abspath(__file__))


class ExhibitC(unittest.TestCase):
    def test_data_matches_the_exhibit(self):
        with open(os.path.join(HERE, "exhibit_c.csv"), encoding="utf-8") as fh:
            rows = {(frozenset((r["location_a"], r["location_b"])), int(r["seconds"]))
                    for r in csv.DictReader(fh)}
        self.assertEqual(rows, {(frozenset((u, v)), w) for u, v, w in er.EXHIBIT})

    def test_hurried_walk(self):
        self.assertEqual(er.hurried(er.mansion, "Master Bath", "Gate"),
                         (["Master Bath", "Bedroom", "Stairs", "Hall", "Kitchen", "Gate"], 18, True))

    def test_fastest_route(self):
        expected = (["Master Bath", "Bedroom", "Library", "Passage", "Gate"], 9)
        for result in (er.dijkstra(er.mansion, "Master Bath"),
                       er.bellman_ford(er.mansion, er.links, "Master Bath")):
            self.assertEqual(er.route(result, "Master Bath", "Gate"), expected)

    def test_every_simple_route(self):
        self.assertEqual([cost for cost, _ in er.routes], [9, 12, 13, 16, 18, 21])

    def test_dead_end_and_boundary_cases(self):
        er.test_cases()


if __name__ == "__main__":
    unittest.main()
