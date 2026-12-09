"""Verify the extra identities for the ten-helper obstruction with integer coefficients."""
import argparse
import hashlib
import json
from collections import defaultdict
from pathlib import Path

EXPECTED = {
    35: "805b6972d5f94ebd1c7b9f5fb43a1c5c14fe253538c6769d6432f0b1b25a2c28",
    37: "40376eb65e12192b4d5e38dfecd01f8cfc3aa1c32e1d5f71b7709976a358e0a1",
}


def add(*a):
    p = defaultdict(int)
    for f in a:
        for m, c in f.items():
            p[m] += c
    return {m: c for m, c in p.items() if c}


def scale(f, c):
    return {m: n*c for m,n in f.items() if n*c}


def mul(f, g):
    p = defaultdict(int)
    for m,c in f.items():
        for n,d in g.items():
            p[tuple(sorted(m+n))] += c*d
    return {m:c for m,c in p.items() if c}


def fadd(*a):
    return tuple(add(*(f[i] for f in a)) for i in (0,1))


def fscale(f,c):
    return tuple(scale(p,c) for p in f)


def fmul(x,y,*rest):
    a,b = x
    c,d = y
    z = (add(mul(a,c),scale(mul(b,d),2)),add(mul(a,d),mul(b,c)))
    return fmul(z,*rest) if rest else z


def var(i):
    return {(i,):1}


def field(i):
    return var(i),var(i+1)


def conjugate(f):
    return f[0],scale(f[1],-1)


def run(path):
    data = path.read_bytes()
    obj = json.loads(data)
    width = obj["variables"]
    assert hashlib.sha256(data).hexdigest() == EXPECTED[width]
    top = {}
    for r in obj["residuals"]:
        cubic = [t for t in r["terms"] if len(t["monomial"]) == 3]
        assert all(t["parameterPower"] == 0 for t in cubic)
        if cubic:
            top[r["name"]] = {tuple(t["monomial"]):int(t["coefficient"]) for t in cubic}
    assert len(top) == 17
    shift = (width-35)//2
    d = field(2)
    v = fadd(field(4),field(6))
    s,t,y,g,h,p = [field(i+shift) for i in (8,10,12,14,16,18)]
    delta,b = fadd(d,fscale(s,-1)),fadd(d,v)
    w,length = fadd(t,fscale(s,-1)),fadd(s,t,h)
    u = 30+2*shift
    zero = {u,20} if width == 35 else {u}
    c = ({():11},{():-6})
    expected = {
        "comparison.difference": fscale(fmul((var(u),{}),delta,delta),-2),
        "detector.twoLinear": fadd(fmul(c,conjugate(fmul(g,v,b))),
                                   fscale(fmul(p,delta,delta),-98)),
        "joint.clearedProduct": fmul(y,b,length),
        "joint.clearedScale": fmul(y,w,length),
    }
    for name,pair in expected.items():
        for i in (0,1):
            row = top[f"{name}.{i}"]
            if name != "comparison.difference":
                row = {m:n for m,n in row.items() if not zero.intersection(m)}
            assert row == pair[i], (width,name,i)
    print(f"{width} variables: comparison, both joint products, and full split detector verified")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("system",nargs="+",type=Path)
    for path in parser.parse_args().system:
        run(path)
