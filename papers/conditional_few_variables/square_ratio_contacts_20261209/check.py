"""Exact checks and coefficient generator for the six-coordinate contact.

The generated systems are integer-complete candidates.  Global soundness
is open; the numerical root lists below are only algebraic fixtures.
"""

import argparse
from collections import defaultdict
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations_with_replacement
from math import gcd
from pathlib import Path
import json


SOURCE = (
    "2b6030a9d58e9f1e6ec63a0914a709f4e29245e3:"
    "computation/alpoge_exceptional47_20261208/system-47.json"
)
SOURCE_HASH = "1e4f38193e2bdd1801b2c6413a3088ebf735d37caf499000b0d4920df7e70586"
SOURCE_PATH = Path(__file__).resolve().with_name("source-system-47.json")


def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def coefficients(roots):
    assert len(roots) == len(set(roots)) == 4
    out = [1]
    for r in roots:
        out = mul(out, [-r, 1])
    assert out[-1] == 1
    return out


def evaluate(poly, x):
    out = 0
    for c in reversed(poly):
        out = out * x + c
    return out


def row(name, terms):
    return {
        "name": name,
        "terms": [
            {"parameterPower": p, "monomial": list(sorted(m)), "coefficient": str(c)}
            for p, m, c in terms
            if c
        ],
    }


def unpack(r):
    return [
        (t["parameterPower"], tuple(t["monomial"]), int(t["coefficient"]))
        for t in r["terms"]
    ]


def quad_value_terms(coeff, x, r, sign=-1):
    a0, a1, a2, a3, a4 = coeff
    return [
        (0, (), sign * a0),
        (0, (x,), sign * a1),
        (0, (r,), sign * a2),
        (0, (x, r), sign * a3),
        (0, (r, r), sign * a4),
    ]


def source():
    raw = SOURCE_PATH.read_bytes()
    assert sha256(raw).hexdigest() == SOURCE_HASH
    parsed = json.loads(raw)
    assert parsed["variables"] == 47 and len(parsed["residuals"]) == 37
    return parsed


def build(parsed, left, right, eighth):
    rows = []
    removed = []
    for old in parsed["residuals"]:
        if old["name"].startswith("contact."):
            removed.append(old["name"])
            continue
        if old["name"] == "height.linearTrace":
            terms = [(0, (40,), 1), (0, (41,), 1), (0, (), -32)]
            found = False
            for p, m, c in unpack(old):
                if m == (40,):
                    assert p == 0 and c == 1
                    found = True
                    continue
                if eighth and m == (26, 26):
                    m = (46, 46)
                terms.append((p, m, 2 * c))
            assert found
            rows.append(row(old["name"], terms))
        else:
            assert all(i <= 39 for _, mon, _ in unpack(old) for i in mon)
            rows.append(old)
    assert len(removed) == 7
    rows.extend([
        row("contact.leftSquare", [(0, (42,), 1), (0, (40, 40), -1)]),
        row("contact.rightSquare", [(0, (43,), 1), (0, (41, 41), -1)]),
        row("contact.rightValue", [(0, (44,), 1)] + quad_value_terms(right, 41, 43)),
        row("contact.ratio", [(0, (44, 45), 1)] + quad_value_terms(left, 40, 42)),
        row("contact.squareRatio", [
            (0, (38, 45), 1), (0, (45, 45), -1),
            (0, (45,), 2), (0, (), -1),
        ]),
    ])
    if eighth:
        rows.append(row("height.inputFourth", [(0, (46,), 1), (0, (26, 26), -1)]))
    n = 46 if eighth else 45
    assert len(rows) == n - 10
    assert max(len(m) for r in rows for _, m, _ in unpack(r)) == 2
    assert {i for r in rows for _, m, _ in unpack(r) for i in m} == set(range(1, n + 1))
    assert next(r for r in rows if r["name"] == "shared.unit") == next(
        r for r in parsed["residuals"] if r["name"] == "shared.unit"
    )
    return {
        "status": "Integer-complete candidate; global soundness open",
        "variables": n, "input": 1, "parameter": "B_anchor",
        "left_coefficients_low_to_high": left,
        "right_coefficients_low_to_high": right,
        "source": SOURCE,
        "residuals": rows,
    }


def expansion(rows, ordered):
    out = defaultdict(int)
    for r in rows:
        terms = unpack(r)
        pairs = (
            ((i, j) for i in range(len(terms)) for j in range(len(terms)))
            if ordered else combinations_with_replacement(range(len(terms)), 2)
        )
        for i, j in pairs:
            p, m, c = terms[i]
            q, n, d = terms[j]
            coefficient = c * d * (1 if ordered or i == j else 2)
            out[p + q, tuple(sorted(m + n))] += coefficient
    return {k: v for k, v in out.items() if v}


def valuation(x, p):
    x = Q(x)
    assert x
    n, d, out = abs(x.numerator), x.denominator, 0
    while n % p == 0:
        n //= p
        out += 1
    while d % p == 0:
        d //= p
        out -= 1
    return out


def prime_support(n):
    n = abs(n)
    out = set()
    p = 2
    while p * p <= n:
        if n % p == 0:
            out.add(p)
            while n % p == 0:
                n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        out.add(n)
    return out


def support(x):
    x = Q(x)
    return prime_support(x.numerator) | prime_support(x.denominator)


def residue(x, modulus):
    x = Q(x)
    assert gcd(x.denominator, modulus) == 1
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def row_value(r, values, anchor=1):
    total = Q(0)
    for p, m, c in unpack(r):
        value = Q(c) * anchor ** p
        for i in m:
            value *= values[i]
        total += value
    return total


def check_contacts(left_roots, right_roots, left, right, chart):
    rows = [r for r in chart["residuals"] if r["name"].startswith("contact.")]
    lifts = parity = 0
    for a in [Q(21), Q(45, 2), Q(73, 3)]:
        pa, pb = [1], [1]
        for root in left_roots:
            pa = mul(pa, [a - root, -1])
        for root in right_roots:
            pb = mul(pb, [a - root, 1])
        leading = -8 * a - left[3] - right[3]
        assert pa[4] == pb[4] == 1
        assert pa[3] - pb[3] == leading != 0
        for n in range(-30, 51, 2):
            for d in range(1, 5):
                z = Q(n, d)
                x, y = a - z, a + z
                av, bv = evaluate(left, x), evaluate(right, y)
                if not av or not bv or av == bv:
                    continue
                cv = (av - bv) ** 2 / (av * bv)
                fv = av / bv
                vals = {38: cv, 39: 1 / cv, 40: x, 41: y,
                        42: x*x, 43: y*y, 44: bv, 45: fv}
                assert all(row_value(r, vals) == 0 for r in rows)
                assert vals[38] * vals[39] == 1 and fv not in (0, 1)
                lifts += 1
                primes = support(av - bv)
                for root in left_roots:
                    primes |= support(x - root)
                for root in right_roots:
                    primes |= support(y - root)
                for p in primes:
                    va, vb, vc = valuation(av, p), valuation(bv, p), valuation(cv, p)
                    assert (vc < 0 and vc % 2 == 1) == ((va + vb) % 2 == 1)
                    assert not (vc > 0 and vc % 2 == 1)
                    if va != vb:
                        assert vc == -abs(va - vb)
                    else:
                        assert vc >= 0 and vc % 2 == 0
                    parity += 1
    # Simple contacts need no prime-distribution assumption for this local check.
    for root in left_roots:
        x = Q(root + 1009)
        y = 50 - x
        av, bv = evaluate(left, x), evaluate(right, y)
        assert valuation(av, 1009) == 1 and valuation(bv, 1009) == 0
        assert valuation((av-bv)**2/(av*bv), 1009) == -1
    for root in right_roots:
        y = Q(root + 1009)
        x = 50 - y
        av, bv = evaluate(left, x), evaluate(right, y)
        assert valuation(av, 1009) == 0 and valuation(bv, 1009) == 1
        assert valuation((av-bv)**2/(av*bv), 1009) == -1
    preparation = 0
    for a in [Q(25, 3), Q(41, 5)]:
        leading = -8*a-left[3]-right[3]
        assert leading
        for p in [2, 7, 11]:
            for depth in range(6, 11):
                z = Q(1, p**depth)
                av, bv = evaluate(left, a-z), evaluate(right, a+z)
                cv = (av-bv)**2/(av*bv)
                assert valuation(cv, p) == 2*(depth+valuation(leading, p)) >= 4
                unit = cv / (leading/z)**2
                assert valuation(unit, p) == 0
                assert residue(unit, 8 if p == 2 else p) == 1
                preparation += 1
        z = Q(10**6)
        av, bv = evaluate(left, a-z), evaluate(right, a+z)
        cv = (av-bv)**2/(av*bv)
        assert 0 < cv < Q(1, 7)
        assert abs(cv*z*z/leading**2-1) < Q(1, 100)
    # Exact numerator cancellation in the fixed-list packet.
    for a, D0, ell, numerator in [(Q(25), 6, 7, 10**6), (Q(73, 3), 6, 11, 10**7)]:
        den = D0*D0*ell*ell
        z = Q(numerator, den)
        ps = [numerator-D0*D0*(a-r)*ell*ell for r in left_roots]
        qs = [numerator-D0*D0*(r-a)*ell*ell for r in right_roots]
        assert all(v.denominator == 1 for v in ps+qs)
        P = Q(1)
        Qprod = Q(1)
        for v in ps:
            P *= v
        for v in qs:
            Qprod *= v
        av, bv = evaluate(left, a-z), evaluate(right, a+z)
        assert av == P/den**4 and bv == Qprod/den**4
        assert (av-bv)**2/(av*bv) == (P-Qprod)**2/(P*Qprod)
    print(f"PASS: {lifts} exact rational contact lifts; {parity} prime-valuation fixtures")
    print(f"PASS: eight simple contacts, {preparation} deep-place fixtures, leading and packet identities")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--left-roots", type=int, nargs=4, default=[1, 4, 7, 8])
    parser.add_argument("--right-roots", type=int, nargs=4, default=[2, 3, 5, 9])
    parser.add_argument("--write", type=Path, help="Write the two algebraic candidate coefficient systems")
    args = parser.parse_args()
    left, right = coefficients(args.left_roots), coefficients(args.right_roots)
    parsed = source()
    systems = [build(parsed, left, right, eighth) for eighth in (False, True)]
    for obj in systems:
        first = expansion(obj["residuals"], False)
        assert first == expansion(obj["residuals"], True)
        assert max(len(m) for _, m in first) == 4
        assert first[0, (1, 1, 1, 1)] == 1
        assert all(p == 0 for p, m in first if m == (1, 1, 1, 1))
        assert {i for _, m in first for i in m} == set(range(1, obj["variables"]+1))
        print(f"PASS: {obj['variables']} coordinates, {len(obj['residuals'])} quadrics, "
              f"degree4, primitive content1, {len(first)} parameter-separated terms")
        if args.write:
            args.write.mkdir(parents=True, exist_ok=True)
            (args.write/f"candidate-{obj['variables']}.json").write_text(json.dumps(obj, indent=2)+"\n")
    if args.left_roots == [1, 4, 7, 8] and args.right_roots == [2, 3, 5, 9]:
        check_contacts(args.left_roots, args.right_roots, left, right, systems[0])
    else:
        print("Custom roots: coefficient compilation checked; fixed local fixture suite skipped")
    print("GLOBAL SOUNDNESS OPEN: these counts are not defining-variable records")


if __name__ == "__main__":
    main()
