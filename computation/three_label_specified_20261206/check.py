"""Independently reconstruct the altered quadrics and the expanded polynomial."""
from collections import Counter
from fractions import Fraction
from math import prod
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def physical(point):
    def pole(z, square, value):
        # Reduction of 16^3 z(z-1)value-(16z-25)^3 by z^2=square.
        return 16**3*(square-z)*value - (16*z-25)*(16**2*square-800*z+625) - 12800*(z*z-square)

    z, z2, q, w, u, w2, outer, h, cor, cor2 = (
        point[k] for k in ("cover", "cover_square", "inner_weight", "outer_cover", "inner_root",
                           "outer_square", "outer_weight", "slope_correction", "correction", "correction_square"))
    t0, t1, t2 = (point[k] for k in ("x2", "x68", "slope2"))
    sq, root, partial = (point[k] for k in ("contact2_square", "contact2_root", "contact2_partial"))
    def factors(a,b):
        return (32*t2-a)*(32*t2-b) + 32**2*(sq-t2*t2)
    h_a, h_b = point["nha"], point["nhb"]
    # Multiply h by h+s+t in the basis (1,sqrt(2)) of the parent field.
    a = h_a+point["nsa"]+point["nta"]
    b = h_b+point["nsb"]+point["ntb"]
    component0 = h_a*a+2*h_b*b+point["pTa"]+point["pZa"]
    component1 = h_a*b+h_b*a+point["pTb"]+point["pZb"]
    return (pole(z,z2,q), q*w-u*u, w2-w*w, pole(w,w2,outer),
            h*(q+1)+1-w, (cor-1)*(q+1)-h, cor2-cor*cor, point["x155"]-outer*cor2,
            sq-t2*t2, root*partial-factors(21,-75)*factors(51,77),
            (w-1)*root-partial*factors(-77,23), 2*(t0-t1+32)+component0,
            2*(t1-t2+32)+component0-component1)


def check_rows(system):
    previous = json.loads((HERE.parent/"three_label_abscissa_20261206"/"system.json").read_text())
    retained = [r for r in previous["residuals"] if r["name"] not in {"joint.gauge","aggregate"}]
    rows, names = system["residuals"], system["coordinates"]
    assert rows[:len(retained)] == retained and names[:130] == previous["coordinates"]
    extra = rows[len(retained):]
    assert len(extra) == 13 and len(rows)==len(retained)+13
    assert all(t["parameterPower"]==0 and len(t["monomial"])<=2 for r in extra for t in r["terms"])
    def observed(p):
        def mon(ids):
            if not ids:
                return 1
            first = p[names[ids[0]-1]]
            return first if len(ids)==1 else first*p[names[ids[1]-1]]
        return tuple(sum(int(t["coefficient"])*mon(t["monomial"]) for t in row["terms"]) for row in extra)
    base = Counter()
    assert observed(base) == physical(base)
    uses = {names[i-1] for row in extra for t in row["terms"] for i in t["monomial"]}
    # Include the complete physical input set even if a candidate row accidentally dropped one.
    uses.update(("cover","cover_square","x155","x2","x68","nha","nhb","nsa","nsb","nta","ntb",
                 "pTa","pTb","pZa","pZb",*names[130:]))
    for v in uses:
        for d in (1,2):
            p=Counter({v:d})
            assert observed(p)==physical(p), v
    for v,w in combinations(sorted(uses),2):
        p=Counter({v:1,w:1})
        assert observed(p)==physical(p), (v,w)


def check_quartic(system):
    exponent=108
    assert system["parameter"]==f"C=193^{exponent}" and system["input"]==1
    C=193**exponent
    poly=Counter()
    for r in system["residuals"]:
        terms=Counter()
        for t in r["terms"]:
            terms[tuple(t["monomial"])]+=int(t["coefficient"])*C**t["parameterPower"]
        for f,cf in terms.items():
            for g,cg in terms.items():
                poly[tuple(sorted(f+g))]+=cf*cg
    poly={m:c for m,c in poly.items() if c}
    spec=spec_from_file_location("quartic_parser",HERE.parent/"joint_contact_pole_20261206"/"check.py")
    parser=module_from_spec(spec)
    spec.loader.exec_module(parser)
    raw=(HERE/"expanded-specified.txt").read_text(encoding="ascii")
    assert parser.parse_literal(raw)==poly
    assert set().union(*map(set,poly))==set(range(1,143))
    assert max(map(len,poly))==4 and poly[1,1,1,1]==1
    cert=json.loads((HERE/"census.json").read_text())
    assert cert==dict(total_variables=142, exponent=exponent,residuals=len(system["residuals"]),
                      monomials=len(poly),coefficient_bits=max(abs(x).bit_length() for x in poly.values()),
                      bytes=len(raw),sha256_expanded=sha256(raw.encode("ascii")).hexdigest())
    return cert

def check_endpoint():
    gamma = (2, 3, 5, 7, 11, 13, 17, 19, 23, 37, 41, 2399)
    scalar_exceptions = (193, 311, 359)
    J, D = prod(gamma), prod(scalar_exceptions)
    def euler(primes):
        return prod(Fraction(p+1, p) for p in primes)
    modular = Fraction(74712001,10**6)*2**68*3**16*5**16*7**4
    assert J == 811898089212210 and D < 2**25
    assert modular*J**2*euler(gamma) < 2**249
    assert modular*(J*D)**2*euler(gamma+scalar_exceptions) < 2**300
    assert 8+2**300*53*36 < 2**320
    assert 300**12*10**7 < 1200**12
    assert 1200*2**320+5000 < 2**333
    anchor = 193**((2*108+1)//4+1)
    assert anchor == 193**55
    assert anchor**5 > 2**(6*333)
    assert anchor > 8*(335+2**274)


if __name__=="__main__":
    system=json.loads((HERE/"system.json").read_text())
    check_rows(system)
    check_endpoint()
    print(json.dumps(check_quartic(system)))
