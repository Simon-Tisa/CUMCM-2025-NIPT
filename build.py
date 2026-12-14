"""Regenerate the checked-in figures and curve samples with the standard library."""
import csv
from pathlib import Path

from model import KNOT, RANK_CORRELATIONS, fitted_fraction

HERE = Path(__file__).resolve().parent
FIGURES, RESULTS = HERE / "figures", HERE / "results"
SERIES = [(20, "#087c7a"), (26, "#295eb6"), (32, "#a55532")]
FONT = "Inter, -apple-system, BlinkMacSystemFont, Helvetica Neue, Arial, sans-serif"


def svg(height, title, desc, body):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="{height}" viewBox="0 0 1080 {height}" role="img" aria-labelledby="title desc">
<title id="title">{title}</title>
<desc id="desc">{desc}</desc>
<g font-family="{FONT}">{body}</g>
</svg>
"""


def trace(bmi, x, y):
    """Draw the two quadratics exactly, up to SVG coordinate rounding."""
    value = lambda w: y(100 * fitted_fraction(w, bmi))
    path = f"M{x(12):.2f} {value(12):.2f}"
    for left, right in ((12, KNOT), (KNOT, 30)):
        mid = (left + right) / 2
        ctrl = 2 * value(mid) - (value(left) + value(right)) / 2
        path += f" Q{x(mid):.2f} {ctrl:.2f} {x(right):.2f} {value(right):.2f}"
    return path


def cover():
    strokes = []
    for i in range(24):
        b = 18 + 17*i/23
        line = trace(b, lambda w: 607 + 28*(w-12), lambda v: 318-22*v)
        strokes.append(f'<path d="{line}" stroke="url(#ink)" stroke-width="1.85" opacity="{1-i/45:.3f}"/>')
    body = f"""
<defs>
 <linearGradient id="bg" x2="1" y2=".3"><stop stop-color="#091934"/><stop offset="1" stop-color="#102e4a"/></linearGradient>
 <linearGradient id="ink"><stop stop-color="#71a8ff" stop-opacity="0"/><stop offset=".26" stop-color="#84a6ff"/><stop offset=".64" stop-color="#67f7de"/><stop offset="1" stop-color="#51b4ff"/></linearGradient>
 <pattern id="grid" width="36" height="36" patternUnits="userSpaceOnUse"><path d="M36 0H0V36" stroke="#c6e6fc" stroke-opacity=".13" fill="none"/></pattern>
 <clipPath id="frame"><rect width="1080" height="258" rx="20"/></clipPath>
</defs>
<g clip-path="url(#frame)">
 <rect width="1080" height="258" fill="url(#bg)"/>
 <path d="M686 0H1080V258H686Z" fill="url(#grid)"/>
 <g fill="none">{''.join(strokes)}</g>
 <path d="M831 22V236" stroke="#d7f9fa" stroke-opacity=".55" stroke-dasharray="4 6"/>
 <text x="46" y="57" font-size="20" font-weight="650" fill="#79ead6" letter-spacing="3">CUMCM 2025  /  PROBLEM C</text>
 <text x="43" y="135" font-size="58" font-weight="700" letter-spacing="-2" fill="#f6fbff">NIPT timing &amp; risk</text>
 <path d="M48 192l10-10 10 10-10 10z" fill="#f2c385"/>
 <text x="82" y="201" font-size="27" font-weight="600" fill="#ffdaa2">National First Prize</text>
 <text x="324" y="201" font-size="25" fill="#c1daf2">·  Zhongguo Cai &amp; team</text>
</g>"""
    return svg(258, "NIPT timing and risk", "2025 CUMCM, Problem C. National First Prize. Zhongguo Cai and team.", body)


def chart():
    x = lambda w: 101 + 46 * (w-12)
    y = lambda v: 450 - (v-6)*43
    parts = ['<rect x="1" y="1" width="1078" height="533" rx="18" fill="#f7faff" stroke="#cedeea"/>',
             '<text x="42" y="54" font-size="32" fill="#142d49" font-weight="700">Fitted Y-chromosome fraction</text>',
             '<text x="43" y="89" font-size="21" fill="#496779">Problem 1  /  Cross-sections at three fixed BMI values</text>']
    for val in (6, 8, 10, 12):
        parts.append(f'<path d="M101 {y(val)}H929" stroke="#d2dee9" stroke-width="1.5"/>')
        parts.append(f'<text x="80" y="{y(val)+7}" fill="#456485" text-anchor="end" font-size="20">{val}%</text>')
    for week in range(12,31,2):
        parts.append(f'<text x="{x(week)}" y="482" fill="#456485" text-anchor="middle" font-size="19">{week}</text>')
    parts.extend([f'<path d="M{x(KNOT)} 145V450" stroke="#778ba6" stroke-dasharray="6 6" stroke-width="2"/>',
                  f'<text x="{x(KNOT)}" y="132" text-anchor="middle" font-size="19" fill="#455775">Model knot</text>',
                  '<text x="515" y="517" text-anchor="middle" font-size="20" fill="#253d5a">Gestational week</text>'])
    for bmi, color in SERIES:
        line = trace(bmi, x, y)
        parts.append(f'<path d="{line}" fill="none" stroke="{color}" stroke-width="4.5" stroke-linecap="round"/>')
        parts.append(f'<circle cx="{x(KNOT)}" cy="{y(fitted_fraction(KNOT,bmi)*100):.1f}" r="6" stroke="#fff" stroke-width="2" fill="{color}"/>')
        parts.append(f'<text x="947" y="{y(fitted_fraction(30,bmi)*100)+7:.1f}" fill="{color}" font-weight="600" font-size="21">BMI {bmi}</text>')
    return svg(535, "Cross-sections of the competition model",
               "Fitted Y fraction by gestational week. Each curve changes slope at week 20 by construction.",
               "\n".join(parts))


def main():
    for path in (FIGURES, RESULTS):
        path.mkdir(exist_ok=True)
    for name, content in (("cover", cover()), ("curves", chart())):
        (FIGURES / (name + ".svg")).write_text(content, encoding="utf-8")
    with (RESULTS / "curves.csv").open("w", encoding="utf-8", newline="") as stream:
        out = csv.writer(stream, lineterminator="\n")
        out.writerow(["week", "bmi", "fitted_percent"])
        for b, _ in SERIES:
            for tick in range(48, 121):
                week = tick/4
                out.writerow([week, b, f"{100*fitted_fraction(week,b):.8f}"])
    with (RESULTS / "correlations.csv").open("w", encoding="utf-8", newline="") as stream:
        out = csv.writer(stream, lineterminator="\n")
        out.writerow(["variable_a", "variable_b", "spearman_rho"])
        for (a, b), rho in RANK_CORRELATIONS.items():
            out.writerow([a, b, f"{rho:.8f}"])


if __name__ == "__main__":
    main()
