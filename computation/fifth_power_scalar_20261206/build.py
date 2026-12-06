"""Construct and verify the fourth-degree polynomials over the rational numbers."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
import json
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
PARENT = HERE.parent / "projective_contacts_20261126"
MIXED_PREFIXES = ("shared.partial_pair.", "new.det0.factor3.", "amplified.det0.product3.")
SCALED = {11, 12, 13, 14, 79, 81, 82, 83}
POLE_ROWS = {"v82.scalar.p2", "v82.scalar.q2", "bbnative.v82.scalar.first",
             "bbnative.v82.scalar.middle", "bbnative.v82.scalar.second"}


def build(source, mixed_rows, exponent):
    old_n = source["variables"]
    rows = [r for r in source["residuals"] if not r["name"].startswith(MIXED_PREFIXES)]
    assert len(source["residuals"]) - len(rows) == len(mixed_rows) == 6
    result = []
    for row in rows + mixed_rows:
        name = row["name"]
        terms = [(t["parameterPower"], t["monomial"], int(t["coefficient"]))
                 for t in row["terms"]]
        if name == "v82.scalar.input":
            assert sorted(terms) == [(0, [79, 80], 1), (0, [87], -1), (0, [88], -9792)]
            continue
        if name == "v82.scalar.inverse":
            assert sorted(terms) == [(0, [79, 86], 1), (0, [87, 87], -1)]
            terms = [(0, [79, 86], 1), (0, [87, 88], -1)]
        elif name in POLE_ROWS:
            assert all(len(m) == 2 and set(m) <= SCALED | {80} for _, m, _ in terms)
            terms = [(p, [86 if i == 80 else i for i in m], c) for p, m, c in terms]
        else:
            assert all(not (set(m) & (SCALED | {80})) for _, m, _ in terms)
        cleaned = [dict(parameterPower=p, monomial=sorted(i - (i > 80) for i in m),
                        coefficient=str(c)) for p, m, c in terms]
        result.append(dict(name=name, terms=cleaned))
    assert source["input"] == 1 and len(result) == len(source["residuals"]) - 1
    return dict(variables=old_n-1, input=1,
                parameter="C=331^N" if old_n == 161 else f"C=331^{exponent}",
                residuals=result)


def coefficients(rows, parameter):
    polynomial = Counter()
    for row in rows:
        terms = [(tuple(term["monomial"]),
                  int(term["coefficient"]) * parameter ** term["parameterPower"])
                 for term in row["terms"]]
        for i, (monomial, coefficient) in enumerate(terms):
            assert len(monomial) <= 2
            for j, (other, weight) in enumerate(terms[:i + 1]):
                polynomial[tuple(sorted(monomial + other))] += (
                    coefficient * weight * (1 if i == j else 2))
    return {m: n for m, n in polynomial.items() if n}


def literal(polynomial):
    output = []
    for m, c in sorted(polynomial.items()):
        variables = [f"x{i}" if k == 1 else f"x{i}^{k}"
                     for i, k in sorted(Counter(m).items())]
        factors = ([str(abs(c))] if not variables or abs(c) != 1 else []) + variables
        output.append(("-" if c < 0 else "+" if output else "") + "*".join(factors))
    return "".join(output)


def deliver(filename, value, write):
    path = HERE / filename
    if write:
        path.write_text(value, encoding="ascii")
    else:
        assert path.read_text(encoding="ascii") == value, filename


def run(exponent, write):
    mixed = json.loads((HERE / "mixed_rows.json").read_text())
    receipt = []
    for n, filename in ((161, "quartic161.json"), (175, "quadrics.json")):
        source = json.loads((PARENT / filename).read_text())
        family_n = 21 if n == 161 else exponent
        system = build(source, mixed[str(n)], family_n)
        new_n = n - 1
        deliver(f"system{new_n}.json", json.dumps(system, separators=(",", ":"))+"\n", write)
        polynomial = coefficients(system["residuals"], 331**family_n)
        assert {i for m in polynomial for i in m} == set(range(1, new_n+1))
        assert max(map(len, polynomial)) == 4 and polynomial[(1,)*4] == gcd(*polynomial.values()) == 1
        txt = literal(polynomial)
        label = "fixture" if n == 161 else "specified"
        deliver(f"expanded{new_n}-{label}.txt", txt, write)
        receipt.append(dict(total_variables=new_n, exponent=family_n, residuals=len(system["residuals"]),
                            monomials=len(polynomial), coefficient_bits=max(abs(c).bit_length() for c in polynomial.values()),
                            bytes=len(txt), sha256_expanded=sha256(txt.encode("ascii")).hexdigest()))
    deliver("census.json", json.dumps(receipt, indent=2)+"\n", write)
    for item in receipt:
        print(json.dumps(item, sort_keys=True))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate the checked artifacts")
    args = parser.parse_args()
    run(38, args.write)
