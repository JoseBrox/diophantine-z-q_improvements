"""Check the generated quartics by reconstructing all rows and parsing the expanded literals."""
from collections import Counter
from itertools import product
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
PARENT = HERE.parent / "projective_contacts_20261126"


def add(*polys):
    result = Counter()
    for poly in polys:
        result.update(poly)
    return {m: c for m, c in result.items() if c}


def times(a, b):
    return add(*({tuple(sorted(m+n)): c*d} for (m,c),(n,d) in product(a.items(), b.items())))


def scaled(p, v):
    return {m:c*v for m,c in p.items()}


def fmul(a, b):
    return (add(times(a[0], b[0]), scaled(times(a[1], b[1]), 2)),
            add(times(a[0], b[1]), times(a[1], b[0])))


def fadd(*ps):
    return tuple(add(*(p[j] for p in ps)) for j in range(2))


def fminus(a, b):
    return fadd(a, tuple(scaled(p,-1) for p in b))


def scalar(i):
    return ({(i,):1} if i else {():1}, {})


def field(i):
    return ({(i,):1}, {(i+1,):1})


def expected_mixed(n):
    # Equations of the pinned homogeneous gate before deleting old coordinate 80.
    u, v = (158,159) if n==161 else (160,161)
    y, w = (160,152) if n==161 else (174,153)
    linear = fadd(scalar(v), ({(133,):1}, {(134,):-1}), ({(19,):1}, {(20,):-2}))
    phi = fadd(scalar(v), fmul(scalar(v), field(143)), fmul(field(119), field(119)))
    units = scalar(u if n==161 else 0)
    equations = {
        "mixed.factor": fminus(fmul(units,field(95)),phi),
        "mixed.product4a": fminus(fmul(units,field(y)), fmul(field(99),field(95))),
        "mixed.product4b": fminus(fmul(scalar(v if n==161 else u),field(w)),fmul(field(y),linear)),
    }
    return {f"{name}.{j}": pair[j] for name,pair in equations.items() for j in range(2)}


def read_row(row, c):
    data = [(tuple(t["monomial"]),int(t["coefficient"])*c**t["parameterPower"]) for t in row["terms"]]
    return add(*({m:v} for m,v in data))


def read_literal(s):
    p = {}
    for term in re.findall(r"[+-]?[^+-]+",s):
        sign = -1 if term.startswith("-") else 1
        factors = term.lstrip("+-").split("*")
        coefficient = sign*(int(factors.pop(0)) if factors[0].isdigit() else 1)
        m = []
        for factor in factors:
            g = re.fullmatch(r"x(\d+)(?:\^(\d+))?",factor)
            assert g
            m.extend([int(g[1])]*int(g[2] or 1))
        monomial = tuple(sorted(m))
        assert tuple(m)==monomial and monomial not in p
        p[monomial] = coefficient
    return p


def verify(item):
    n = item["total_variables"]+1
    c = 331**item["exponent"]
    old = json.loads((PARENT/("quartic161.json" if n==161 else "quadrics.json")).read_text())
    new = json.loads((HERE/f"system{n-1}.json").read_text())
    old_rows = {r["name"]:read_row(r,c) for r in old["residuals"]}
    for name in list(old_rows):
        if name.startswith(("shared.partial_pair.","new.det0.factor3.","amplified.det0.product3.")):
            del old_rows[name]
    old_rows.update(expected_mixed(n))
    del old_rows["v82.scalar.input"]
    # For each physical native row restore x80=R*x86 and divide original
    # x11..14, x79 and x81..83 by R. Track R-powers separately.
    scales = {11,12,13,14,79,80,81,82,83}
    adapted = {}
    for name,p in old_rows.items():
        terms = []
        for m,coef in p.items():
            degree_r = sum(i in scales for i in m)
            if name=="v82.scalar.inverse":
                if m == (87,87):
                    m=(87,88)
                else:
                    assert degree_r==1
            elif any(i in scales for i in m):
                assert degree_r==2
            clean = tuple(sorted((86 if i==80 else i) for i in m))
            terms.append({tuple(i-(i>80) for i in clean):coef})
        adapted[name]=add(*terms)
    observed={r["name"]:read_row(r,c) for r in new["residuals"]}
    assert len(observed)==len(new["residuals"])==item["residuals"] and observed==adapted
    poly=add(*(times(r,r) for r in observed.values()))
    label = "fixture" if n==161 else "specified"
    expanded=(HERE/f"expanded{n-1}-{label}.txt").read_text()
    assert read_literal(expanded)==poly
    assert len(poly)==item["monomials"] and len(expanded)==item["bytes"]
    assert poly[(1,)*4]==1 and max(map(len,poly))==4
    assert len(set(i for m in poly for i in m))==n-1
    print(f"Verified {n-1} variables and all {len(poly)} monomials at N={item['exponent']}.")


def check_explicit_endpoint():
    n = 38
    depth = 5*(2*n+1)//4+1
    anchor = 331**depth
    extra = 47*331*1019*2053
    # log D < 35 and log K < 710. The elementary estimates in the proof
    # are intentionally rounded outward before they enter the old endpoint.
    assert depth == 97 and anchor > 2**810
    assert extra < 2**35 and 2**237*extra**2*36 < 2**320
    assert 56*331**(2*n+1) < 2**710
    assert 3000*2**320 + 1000*(710+50) < anchor


if __name__=="__main__":
    check_explicit_endpoint()
    for item in json.loads((HERE/"census.json").read_text()):
        verify(item)
