"""Test parameter-independent ranks of the two published systems over F_101."""
from collections import defaultdict
import json
from pathlib import Path

SYSTEMS = Path(__file__).resolve().parents[2] / "computation/seventh_power_scalar_20261206"


def rank(rows, prime=101):
    pivots = {}
    for row in rows:
        vector = {k: c % prime for k, c in row.items() if c % prime}
        while vector:
            column = max(vector)
            coefficient = vector[column]
            if column not in pivots:
                inverse = pow(coefficient, -1, prime)
                pivots[column] = {k: v * inverse % prime for k, v in vector.items()}
                break
            for k, value in pivots[column].items():
                new = (vector.get(k, 0) - coefficient * value) % prime
                if new:
                    vector[k] = new
                else:
                    vector.pop(k, None)
    return len(pivots)


def verify(n, expected_rows):
    system = json.loads((SYSTEMS / f"system{n}.json").read_text())
    rows = system["residuals"]
    assert len(rows) == expected_rows and system["variables"] == n
    varying = {tuple(t["monomial"]) for row in rows for t in row["terms"]
               if len(t["monomial"]) == 2 and t["parameterPower"]}
    fixed_columns, hessian_rows = [], []
    for row in rows:
        fixed = defaultdict(int)
        hessian = defaultdict(lambda: defaultdict(int))
        for term in row["terms"]:
            monomial = tuple(term["monomial"])
            if len(monomial) != 2:
                continue
            i, j = monomial
            c = int(term["coefficient"])
            if monomial not in varying:
                fixed[monomial] += c
            if not term["parameterPower"]:
                hessian[i][j] += c
                hessian[j][i] += c
        fixed_columns.append(fixed)
        if all(t["parameterPower"] == 0 for t in row["terms"]):
            hessian_rows.extend(hessian.values())
    observed = rank(fixed_columns), rank(hessian_rows)
    assert observed == (expected_rows, n)
    print(f"{n} variables: fixed-column quadratic rank {observed[0]}, stacked Hessian rank {observed[1]}.")


if __name__ == "__main__":
    verify(159, 133)
    verify(173, 145)
