"""Construct and check the 159- and 173-variable quartics using the fifth-power tables."""
from argparse import ArgumentParser
from hashlib import sha256
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PARENT = HERE.parent / "fifth_power_scalar_20261206"
spec = importlib.util.spec_from_file_location("fifth_power_build", PARENT/"build.py")
previous = importlib.util.module_from_spec(spec)
spec.loader.exec_module(previous)
# These are the pre-deletion 161 source labels; coordinate 80 already disappeared.
def comp(i):
    return i - int(i>80)


def term(coefficient, *monomial, power=0):
    return dict(parameterPower=power, monomial=sorted(monomial), coefficient=str(coefficient))


def scalar_rows():
    # W=w0+w1*x37, T=1/W, V=R-K; K=1351*C^2.  The cubic is
    # (W^3+pW)(R-K)=qK and W=96y+311.
    w0, w1, p, q, k = 230807, 517912657920, -388947, 90882286, 1351
    u, t, r = comp(37), comp(76), comp(88)-1
    return {
        "scalar.depressed.reciprocal": [term(w0,t),term(w1,u,t),term(-1)],
        "scalar.depressed.linearized": [term(w0,r),term(w1,u,r),term(p,t,r),
             term(-k*w0,power=2),term(-k*w1,u,power=2),term(-k*p,t,power=2),
             term(-k*q,t,t,power=2)]
    }


def build(n):
    source = json.loads((PARENT / f"system{n}.json").read_text())
    square, raw = comp(87), comp(88)
    weights = {comp(i):1 for i in (5,6,10,109,110)}
    weights.update({comp(i):2 for i in (11,12,13,14,79,81,82,83)})
    weights.update({square:2,raw:1})
    scale = {
        **{k:2 for k in ("detector0.p2.definition","detector0.q2.definition","detector1.q2.definition",
                         "v82.point.r2.0","v82.point.r2.1","v82.scalar.inverse")},
        "v82.point.sum.0":1, "v82.point.sum.1":1,
    }
    if n == 174:
        detector_weights = {3:2,4:1,5:2,6:2,7:2,8:1,9:2,10:1,
                            65:4,66:1,67:2,73:4,74:1,75:2}
        weights = {comp(i):e for i,e in detector_weights.items()}
        weights.update({comp(i):2 for i in (11,12,13,14,79,81,82,83)})
        weights.update({square:2,raw:1})
        scale = {"v82.scalar.inverse":2}
        for j in (0,1):
            scale.update({f"detector{j}.p2.definition":4,
                          f"bbnative.detector{j}.firstConic":4,
                          f"bbnative.detector{j}.Bh.definition":2,
                          f"detector{j}.q2.definition":4 if j==0 else 2,
                          f"bbnative.detector{j}.secondConic":2})
    # B/R^3=hat_tau after moving from power five to seven. Thus all native
    # scaled coordinates in the conic equations have moved by R^2, including
    # x86 when it stands for B/R on the old native side. Its physical trace
    # definition in the point block keeps the original gauge.
    replaced = scalar_rows()
    result=[]
    for row in source["residuals"]:
        name=row["name"]
        if name=="unit.R_square":
            continue
        if name in replaced:
            fresh=replaced[name]
        elif name in previous.POLE_ROWS:
            fresh=[term(int(t["coefficient"]),*(i-(i>square) for i in t["monomial"]),
                        power=t["parameterPower"]) for t in row["terms"]]
        else:
            fresh=[]
            for t in row["terms"]:
                m=t["monomial"]
                power_r=sum(weights.get(i,0) for i in m) - scale.get(name,0)
                a=[i for i in m if i not in (square,raw)]
                assert 0<=power_r<=2-len(a),(name,m,power_r)
                a.extend([raw]*power_r)
                fresh.append(term(int(t["coefficient"]),*(i-(i>square) for i in a),
                                  power=t["parameterPower"]))
        result.append(dict(name=name,terms=fresh))
    assert len(result)==len(source["residuals"])-1
    return dict(variables=n-1,input=1,parameter="C=193^N" if n==160 else "C=193^71",residuals=result)


def main(write):
    certificates=[]
    for n, exponent, label in [(160,21,"fixture"),(174,71,"specified")]:
        system=build(n)
        rows=system["residuals"]
        poly=previous.coefficients(rows,193**exponent)
        assert poly[(1,1,1,1)]==1 and max(map(len,poly))==4
        assert {v for m in poly for v in m}==set(range(1,n))
        literal=previous.literal(poly)
        cert=dict(total_variables=n-1, exponent=exponent, residuals=len(rows), monomials=len(poly),
                  coefficient_bits=max(abs(c).bit_length() for c in poly.values()),bytes=len(literal),
                  sha256_expanded=sha256(literal.encode("ascii")).hexdigest())
        certificates.append(cert)
        for name,data in [(f"system{n-1}.json",json.dumps(system,separators=(",",":"))+"\n"),
                          (f"expanded{n-1}-{label}.txt",literal)]:
            path=HERE/name
            if write:path.write_text(data,encoding="ascii")
            else:assert path.read_text(encoding="ascii")==data,name
        print(json.dumps(cert,sort_keys=True))
    path=HERE/"census.json"
    summary=json.dumps(certificates,indent=2)+"\n"
    if write:path.write_text(summary)
    else:assert path.read_text()==summary


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--write",action="store_true")
    main(parser.parse_args().write)
