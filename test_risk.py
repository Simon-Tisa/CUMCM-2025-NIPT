import unittest
import xml.etree.ElementTree as ET

from risk import EXAMPLES, figure, scores, wilson_lower


class RiskArchiveTest(unittest.TestCase):
    def test_group1_archived_rows(self):
        expected = [
            (0.8425539219962727, 0.22713815789473688, 0.315475412497346),
            (0.7008472464490406, 0.2210526315789474, 0.43045955906461897),
        ]
        for row, target in zip(EXAMPLES, expected):
            actual = (wilson_lower(*row[1:]), *scores(*row))
            for a, b in zip(actual, target):
                self.assertAlmostEqual(a, b, places=12)

    def test_ranking_and_figure(self):
        first, second = [scores(*row) for row in EXAMPLES]
        self.assertGreater(first[0], second[0])
        self.assertLess(first[1], second[1])
        self.assertEqual(len(ET.fromstring(figure()).findall(".//{*}circle")), 41)

    def test_invalid_count(self):
        for counts in [(0, 0), (5, 4), (-1, 2)]:
            with self.assertRaises(ValueError):
                wilson_lower(*counts)
