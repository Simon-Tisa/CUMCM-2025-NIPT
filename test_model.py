"""Checks against the archived MATLAB expression and output files."""
import csv
import unittest
from pathlib import Path
from xml.etree import ElementTree

from model import fitted_fraction, slope_change

ROOT = Path(__file__).resolve().parent


class ModelTest(unittest.TestCase):
    def test_reference_expression(self):
        for b in (18, 25, 35):
            for w in (12, 17.5, 20, 23.5, 30):
                h = max(0, w-20)
                expected = (0.096479 + w*(0.013930 - 0.000690*w + 0.000248*b)
                            + b*(-0.006134 + 0.000005*b)
                            + h*(0.029171 - 0.000122*h - 0.000414*b))
                self.assertAlmostEqual(fitted_fraction(w, b), expected, places=13)

    def test_continuity(self):
        for b in (18, 28, 35):
            for near in (20 - 1e-7, 20 + 1e-7):
                self.assertAlmostEqual(fitted_fraction(20, b), fitted_fraction(near, b), places=7)

    def test_analytic_slope_jump(self):
        eps = 1e-5
        for b in (18, 24, 28, 35):
            left = (fitted_fraction(20, b) - fitted_fraction(20-eps, b)) / eps
            right = (fitted_fraction(20+eps, b) - fitted_fraction(20, b)) / eps
            self.assertAlmostEqual(right-left, slope_change(b), places=7)

    def test_bounds(self):
        for w, b in [(11, 19), (18, 40), (float('nan'), 30), (31, 25)]:
            with self.assertRaises(ValueError):
                fitted_fraction(w, b)

    def test_published_points(self):
        with (ROOT / "results" / "curves.csv").open(encoding="utf8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 73*3)
        for row in rows:
            v = fitted_fraction(float(row["week"]), float(row["bmi"]))
            self.assertAlmostEqual(v * 100, float(row["fitted_percent"]), places=7)

    def test_chart_markup(self):
        for name in ("curves", "cover"):
            root = ElementTree.parse(ROOT / "figures" / (name + ".svg")).getroot()
            self.assertEqual(root.tag, "{http://www.w3.org/2000/svg}svg")
