"""Explore the archived competition model from Problem 1, using aggregate inputs only.

The coefficients and three rank correlations are transcribed from our team's
archive. See SOURCES.md for the exact files. No individual records are used.
"""
from math import isfinite

# Term order: 1, w, b, h, w^2, b^2, h^2, w*b, h*b.  h = max(0, w - KNOT)
BETA = (0.096479, 0.013930, -0.006134, 0.029171, -0.000690,
        0.000005, -0.000122, 0.000248, -0.000414)
KNOT = 20
# From the off-diagonal entries of spearman_corr_matrix.csv.
RANK_CORRELATIONS = {
    ("Y fraction", "Week"): 0.09686325790245937,
    ("Y fraction", "BMI"): -0.13556564257535597,
    ("Week", "BMI"): 0.14233150950042006,
}


def fitted_fraction(week, bmi):
    """Return the fitted fraction on the plotting domain of the MATLAB script."""
    if not (isfinite(week) and 12 <= week <= 30):
        raise ValueError("Week must be within the plotted range [12, 30].")
    if not (isfinite(bmi) and 18 <= bmi <= 35):
        raise ValueError("BMI must be within the plotted range [18, 35].")
    w, b, h = week, bmi, max(0, week - KNOT)
    terms = (1, w, b, h, w*w, b*b, h*h, w*b, h*b)
    return sum(coef * term for coef, term in zip(BETA, terms))


def slope_change(bmi):
    """Right derivative minus left derivative at the knot, in fraction/week."""
    fitted_fraction(KNOT, bmi)  # Check the plotting range.
    return BETA[3] + BETA[8] * bmi
