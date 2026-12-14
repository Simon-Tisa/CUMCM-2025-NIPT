"""Recreate two aggregate rows from the team's Problem 2 threshold scan.

See SOURCES.md. The scores are contest objectives, not probabilities of harm.
Run with Python 3.9+; no individual data or third-party packages are needed.
"""
from math import sqrt
from pathlib import Path

# (week threshold, records marked yes, records retained), Group1, lines 652/702.
EXAMPLES = ((24, 31, 32), (25, 9, 9))


def wilson_lower(yes, n, z=1.96):
    if n <= 0 or not 0 <= yes <= n:
        raise ValueError("Expected 0 <= yes <= n with n > 0")
    p = yes / n
    radius = z * sqrt((p * (1 - p) + z * z / (4 * n)) / n)
    return max(0.0, (p + z * z / (2 * n) - radius) / (1 + z * z / n))


def objective(week, proportion):
    """Weighted error proxy plus a normalized timing penalty, as archived."""
    return 0.7 * (1 - proportion) + 0.3 * (week - 11) / 19


def scores(week, yes, n):
    lower = wilson_lower(yes, n)
    return objective(week, yes / n), objective(week, lower)


def figure():
    ink, teal = "#112d45", "#00675e"
    g = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 467" width="1080" height="467" role="img" aria-labelledby="t d">',
         '<title id="t">Why 9 out of 9 can lose to 31 out of 32</title>',
         '<desc id="d">The two scores rank the same pair of thresholds in opposite orders. A lower score is better.</desc>',
         '<rect x="1" y="1" width="1078" height="465" rx="20" fill="#f7faff" stroke="#cedeea"/>',
         '<g font-family="Helvetica Neue,Arial,sans-serif">']

    def label(x, y, s, size=21, color=ink, weight=500, anchor="start"):
        g.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
                 f'fill="{color}" text-anchor="{anchor}">{s}</text>')

    label(42, 50, "02   /   TIMING MODEL     +     GROUP 1", 18, teal, 700)
    label(40, 103, "When does a perfect sample lose?", 40, ink, 700)
    label(42, 144, "The smaller sample looks better until we account for uncertainty.", 23, "#415e77")
    label(42, 203, "Retained records", 20, ink, 600)
    for x, header in [(512, "Observed"), (664, "Lower bound"), (825, "Raw score"), (977, "Cautious score")]:
        label(x, 203, header, 19, ink, 600, "middle")
    g.append('<path d="M42 220H1038 M42 389H1038" stroke="#cddce8" stroke-width="2"/>')
    for i, (week, yes, n) in enumerate(EXAMPLES):
        y = 265 + 80*i
        label(42, y+7, f"Week ≥ {week}", 20)
        for j in range(n):
            cx, cy = 172 + (j % 16)*11.6, y+(-8 if n > 16 else 0)+(j//16)*16
            fill = "#13897c" if j < yes else "white"
            g.append(f'<circle cx="{cx:.1f}" cy="{cy}" r="4.1" fill="{fill}" stroke="#087970"/>')
        label(418, y+7, f"{yes}/{n}", 21, ink, 600, "end")
        for x, rate in [(512, yes/n), (664, wilson_lower(yes,n))]:
            label(x, y+8, f"{100*rate:.1f}%", 24, ink, 500, "middle")
        for j, score in enumerate(scores(week, yes, n)):
            x = (825, 977)[j]
            smaller = score == min(scores(*example)[j] for example in EXAMPLES)
            if smaller:
                g.append(f'<rect x="{x-61}" y="{y-24}" width="122" height="48" rx="10" fill="#ceeee7"/>')
            label(x, y+9, f"{score:.4f}", 25, teal if smaller else ink, 700 if smaller else 400, "middle")
    label(42, 434, "Filled dots = yes. The rows overlap.", 19, "#415e77")
    label(1038, 434, "Green shading marks the lower score in each column.", 19, teal, 600, "end")
    return "\n".join(g + ["</g></svg>", ""])


if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "figures" / "risk.svg"
    out.parent.mkdir(exist_ok=True)
    out.write_text(figure(), encoding="utf-8")
