"""Generate and certify the two quartics of primitive height 9B+151."""
import argparse
import hashlib
import json
from collections import defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement
from math import comb, gcd, lcm, prod
from pathlib import Path
from random import Random

PINS = {
    47: "917690cbee8a9e38db5b26baed66a0cfb552c1a5e0deaa2d1b44f1790ad0dd51",
    49: "933ae3eb183f2613c88441f71fd2564e79c5ffbd3bbe55bfe06f8c072b909027",
}


def diagonal(width):
    if width == 49:
        return 9, {41: Fraction(1, 9), 42: 2, 43: Fraction(2, 3), 44: 2,
                   45: Fraction(4, 27), 46: 2, 47: 4, 48: 18, 49: 3}
    multipliers = dict.fromkeys((2, 3, 4, 5, 6, 7, 22, 23, 24, 25), 3)
    multipliers.update({26: Fraction(1, 6), 39: Fraction(1, 9), 40: 2,
                        41: Fraction(2, 3), 42: 2, 43: Fraction(4, 27),
                        44: 2, 45: Fraction(4, 3), 46: 12})
    return 63, multipliers


def eval_row(row, parameter, variables):
    return sum(int(t["coefficient"]) * parameter**t["parameterPower"] *
               prod(variables[i] for i in t["monomial"]) for t in row["terms"])


def expand(rows, ordered):
    out = defaultdict(lambda: [0]*5)
    for row in rows:
        terms = [(tuple(t["monomial"]), t["parameterPower"], int(t["coefficient"])) for t in row["terms"]]
        pairs = ((a, b) for a in range(len(terms)) for b in range(len(terms))) if ordered else combinations_with_replacement(range(len(terms)), 2)
        for a, b in pairs:
            m, p, c = terms[a]
            n, q, d = terms[b]
            out[tuple(sorted(m+n))][p+q] += c*d*(1 if ordered or a == b else 2)
    return {m: v for m, v in out.items() if any(v)}


def run(path, dest):
    raw = path.read_bytes()
    source = json.loads(raw)
    width = source["variables"]
    assert hashlib.sha256(raw).hexdigest() == PINS[width]
    modulus, scales = diagonal(width)
    rows, contents = [], []
    for row in source["residuals"]:
        values = [Fraction(int(t["coefficient"]) * modulus**t["parameterPower"]) *
                  prod(scales.get(i, 1) for i in t["monomial"]) for t in row["terms"]]
        denom = lcm(*(v.denominator for v in values))
        content = Fraction(gcd(*(int(v*denom) for v in values)), denom)
        contents.append(content)
        terms = []
        for original, value in zip(row["terms"], values):
            normalized = value / content
            assert normalized.denominator == 1
            terms.append({**original, "coefficient": str(normalized.numerator)})
        rows.append({"name": row["name"], "terms": terms})
    coeffs = expand(rows, True)
    assert coeffs == expand(rows, False)
    maximum = [7, 0, 0, 0, 9*modulus**4]
    unit_monomial = (14, 14, 16, 16) if width == 47 else (1, 1, 1, 1)
    assert coeffs[()] == maximum and coeffs[unit_monomial] == [1, 0, 0, 0, 0]
    for coeff in coeffs.values():
        for sign in (-1, 1):
            # All coefficients after the shift S=s+3 must be nonnegative.
            for j in range(5):
                assert sum(comb(k, j)*3**(k-j)*(maximum[k]-sign*coeff[k])
                           for k in range(j, 5)) >= 0
    rng = Random(width)
    for s in (1, 3, 5, 7, 11, 17, 33, 99):
        x = [Fraction(rng.randint(-9, 9), rng.randint(1, 9)) for _ in range(width+1)]
        prev = [v*scales.get(i, 1) for i, v in enumerate(x)]
        for old, new, content in zip(source["residuals"], rows, contents):
            assert eval_row(old, modulus*s, prev) == content*eval_row(new, s, x)
    result = {"variables": width, "input": 1, "parameter": "S",
              "parent_B": f"({modulus}*S)^4-16", "residuals": rows}
    encoded = json.dumps(result, indent=2) + "\n"
    if dest is not None:
        (dest / f"system-{width}.json").write_text(encoded)
    print(f"{width} variables, T={modulus}S, degree 4, height 9T^4+7 for odd S>=3; "
          f"{len(coeffs)} coefficient polynomials, two expansions and eight exact row substitutions")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sources", type=Path, nargs="+")
    parser.add_argument("--write", type=Path)
    args = parser.parse_args()
    for path in args.sources:
        run(path, args.write)
