#!/usr/bin/env python3
"""Independent, standard-library fixture audit. No arithmetic-prime theorem tested."""
from collections import Counter
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "one_conic_quartic129_20261206"
P = 1000003


def clean(poly):
    return {m: c for m, c in poly.items() if c}


def multiply(a, b):
    out = Counter()
    for m, c in a.items():
        for n, d in b.items():
            out[tuple(sorted(m+n))] += c*d
    return clean(out)


def power(a, n):
    out = {(): 1}
    for _ in range(n):
        out = multiply(out, a)
    return out


def literal(poly):
    output = []
    for m, c in sorted(poly.items()):
        factors = [str(abs(c))] if not m or abs(c) != 1 else []
        factors.extend(f"x{i}" if k == 1 else f"x{i}^{k}"
                       for i, k in sorted(Counter(m).items()))
        output.append(("-" if c < 0 else "+" if output else "") + "*".join(factors))
    return "".join(output)


def quadratic_rank(rows):
    basis = {}
    for row in rows:
        a = {m: c % P for m, c in row.items() if len(m) == 2 and c % P}
        for pivot, b in basis.items():
            scale = a.get(pivot, 0)
            if scale:
                for m, c in b.items():
                    a[m] = (a.get(m, 0) - scale*c) % P
                    if a[m] == 0:
                        del a[m]
        if a:
            pivot = min(a)
            inv = pow(a[pivot], -1, P)
            basis[pivot] = {m: (c*inv) % P for m, c in a.items()}
    return len(basis)


def audit_pivots(rows, input_id):
    candidates = []
    successes = []
    for i, row in enumerate(rows):
        for m, a in row.items():
            if len(m) != 1 or m[0] == input_id:
                continue
            v = m[0]
            if any(v in n and len(n) > 1 for n in row):
                continue
            candidates.append((i,v))
            sub = {n: -b for n,b in row.items() if n != m}
            sq = power(sub, 2)
            bad = False
            for j, r in enumerate(rows):
                if i == j:
                    continue
                new = Counter()
                for n,b in r.items():
                    k = n.count(v)
                    rest = tuple(w for w in n if w != v)
                    for q,c in ({():1},sub,sq)[k].items():
                        new[tuple(sorted(rest+q))] += b*a**(2-k)*c
                if any(c and len(n) > 2 for n,c in new.items()):
                    bad = True
                    break
            if not bad:
                successes.append((i,v))
    return candidates, successes


def main():
    data = json.loads((SOURCE / "system.json").read_text())
    assert data["variables"] == len(data["coordinates"]) == len(set(data["coordinates"])) == 129
    assert data["input"] == 1 and data["coordinates"][0] == "x1"
    rows = []
    for r in data["residuals"]:
        out = Counter()
        for t in r["terms"]:
            m = tuple(t["monomial"])
            assert len(m) <= 2 and tuple(sorted(m)) == m
            assert all(1 <= i <= 129 for i in m)
            out[m] += int(t["coefficient"]) * 193**(20*t["parameterPower"])
        rows.append(clean(out))
    assert len(rows) == 110
    total = Counter()
    for row in rows:
        for m,c in multiply(row,row).items():
            total[m] += c
    total = clean(total)
    assert max(map(len,total)) == 4
    assert set().union(*(set(m) for m in total)) == set(range(1,130))
    assert total[(1,)*4] == 1
    assert len(total) == 2082
    assert max(abs(c).bit_length() for c in total.values()) == 610
    body = literal(total)
    assert len(body) == 46032
    assert body.encode("ascii") == (SOURCE / "expanded-fixture.txt").read_bytes()
    rank = quadratic_rank(rows)
    assert rank == 110
    candidates, successes = audit_pivots(rows,data["input"])
    assert len(candidates) == 46 and not successes
    print("PASS: exact 129-variable fixture; quadratic row rank 110; 46 direct pivots, 0 reductions")


if __name__ == "__main__":
    main()
