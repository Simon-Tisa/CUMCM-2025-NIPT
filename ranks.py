"""Compute pairwise Spearman coefficients on complete triples in a local CSV.

The command prints summary statistics only. A CSV exported from the original
preprocessing pipeline needs headers week,bmi,y_fraction (or the original
Chinese headers). The bundled curve grid contains model outputs and is not
an input to this step.
"""
import argparse
import csv
import math
from itertools import combinations

FIELDS = (("week", "检测孕周"), ("bmi", "孕妇BMI"), ("y_fraction", "Y染色体浓度"))


def midranks(values):
    """Assign ranks 1 through n, with the average rank for ties."""
    order = sorted(range(len(values)), key=values.__getitem__)
    result = [0.0] * len(order)
    start = 0
    while start < len(order):
        stop = start + 1
        while stop < len(order) and values[order[stop]] == values[order[start]]:
            stop += 1
        for i in order[start:stop]:
            result[i] = (start + 1 + stop) / 2
        start = stop
    return result


def spearman(left, right):
    if len(left) != len(right) or len(left) < 3:
        raise ValueError("Provide at least three paired observations.")
    mean = (len(left) + 1) / 2
    x = [r - mean for r in midranks(left)]
    y = [r - mean for r in midranks(right)]
    denominator = math.sqrt(sum(v*v for v in x) * sum(v*v for v in y))
    if denominator == 0:
        raise ValueError("Rank correlation is undefined for a constant column.")
    return sum(a*b for a, b in zip(x, y)) / denominator


def read_complete(file):
    reader = csv.DictReader(file)
    header = reader.fieldnames or []
    columns = []
    for group in FIELDS:
        key = next((s for s in group if s in header), None)
        if not key:
            raise ValueError("Missing column " + group[0])
        columns.append(key)
    for record in reader:
        try:
            values = tuple(float(record[k]) for k in columns)
        except (ValueError, TypeError):
            continue
        if all(math.isfinite(v) for v in values):
            yield values


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    with open(args.csv_file, encoding="utf-8-sig", newline="") as f:
        rows = list(read_complete(f))
    if len(rows) < 3:
        parser.error("Fewer than three complete records.")
    print("Complete rows:", len(rows))
    for i, j in combinations(range(3), 2):
        r = spearman([v[i] for v in rows], [v[j] for v in rows])
        print(FIELDS[i][0], FIELDS[j][0], f"{r:.8f}")


if __name__ == "__main__":
    main()
