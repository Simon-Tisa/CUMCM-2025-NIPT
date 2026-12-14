"""Tests use arbitrary small vectors without participant data."""
from io import StringIO
from unittest import TestCase

from ranks import midranks, read_complete, spearman


class RankTest(TestCase):
    def test_average_ties(self):
        self.assertEqual(midranks([3, 1, 2, 2]), [4, 1, 2.5, 2.5])

    def test_reverse_order(self):
        self.assertAlmostEqual(spearman([1, 2, 3], [20, 5, 2]), -1.0)

    def test_tied_rho(self):
        self.assertAlmostEqual(spearman([1, 2, 2, 4], [1, 3, 2, 4]), (4.5/5)**0.5)

    def test_undefined(self):
        with self.assertRaises(ValueError):
            spearman([1, 1, 1], [3, 4, 5])

    def test_drop_incomplete(self):
        for header in ("week,bmi,y_fraction", "检测孕周,孕妇BMI,Y染色体浓度"):
            csv = StringIO(header + "\n1,2,3\n4,,6\n7,8,NaN\n")
            self.assertEqual(list(read_complete(csv)), [(1, 2, 3)])
