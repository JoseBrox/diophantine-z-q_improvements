#!/usr/bin/env python3
"""Independently replay the 39-coordinate quartic from the 40-coordinate rows.

Uses the earlier independent reconstruction in the sibling directory. An optional --receipt compares
with the author's fixture JSONL. No constructor is imported.
"""

from argparse import ArgumentParser
from collections import defaultdict
from hashlib import sha256
from itertools import product
import json
from math import gcd
from pathlib import Path
from random import Random

from sympy import Poly, QQ, Rational

import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "trace40_20261212"))
from independent40 import COORDINATES as PARENT, build as parent_rows, evaluate


COORDINATES = PARENT[:29] + PARENT[30:]
FIXTURES = ((29,1,2901,2),(197,3,19702,3),(421,5,42101,4))


def build(fixture):
    q = fixture[0]
    rows = parent_rows(*fixture)
    _,_,H0,H1,K0,_,W0,W1,s0,s1,t0,t1,h0,h1,w0,w1 = PARENT[:16]
    u,Rstar,_,_,_,Zg = COORDINATES[24:30]
    r0 = -h0-t0-11*w0+12*w1
    r1 = -h1-t1+6*w0-11*w1
    J = -2*(s0+t0)-4*(h1+s1+t1)
    norm = (J-2*r1)**2 - 2*(Rational(1,4)+r0+2*r1)**2
    norm += q*(w0*w0-2*w1*w1)
    D0,D1 = 6*H0+8*H1,2*K0
    C1 = s1+h1-W1
    out = (*rows[:17], Rstar*D0-norm-u*(D0-D1), *rows[18:21],
           u*Zg-C1*C1-u-2*Rstar*W0, *rows[23:])
    assert all(not e.has(PARENT[29]) for e in out)
    return out


def report(fixture):
    q = fixture[0]
    rows = [Poly(e,*COORDINATES,domain=QQ).clear_denoms(convert=True)[1] for e in build(fixture)]
    assert len(rows)==29 and all(row.total_degree()==2 for row in rows)
    sparse = defaultdict(int)
    row_terms = []
    for row in rows:
        terms = {e:int(c) for e,c in row.as_dict().items()}
        row_terms.append(terms)
        for (e,c),(f,d) in product(terms.items(),repeat=2):
            sparse[tuple(a+b for a,b in zip(e,f,strict=True))] += c*d
    out = {e:c for e,c in sparse.items() if c}
    assert out==sum((row*row for row in rows),rows[0]*0).as_dict()
    assert len({i for e in out for i,k in enumerate(e) if k})==len(COORDINATES)==39
    assert max(map(sum,out))==4 and gcd(*out.values())==out[(4,)+(0,)*38]==1
    rng = Random(3900+q)
    for mod,_ in product((2,3,q,193,1009),range(5)):
        values = [rng.randrange(mod) for _ in COORDINATES]
        assert evaluate(out,values,mod)==sum(evaluate(r,values,mod)**2 for r in row_terms)%mod
    standard = sha256(json.dumps(sorted(out.items()),separators=(',',':')).encode()).hexdigest()
    text = ''.join(''.join(map(str,e))+' '+str(c)+'\n' for e,c in sorted(out.items()))
    return dict(q=q,fixture=fixture,variables=len(COORDINATES),rows=len(rows),degree=4,content=1,
                terms=len(out),largest=max(map(abs,out.values())),digest=standard,
                sha256=sha256(text.encode('ascii')).hexdigest(),modular_checks=25,input_coefficient=1)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--receipt',type=Path)
    args = parser.parse_args()
    results = [report(fix) for fix in FIXTURES]
    if args.receipt is not None:
        expected = [item for item in map(json.loads,args.receipt.read_text().splitlines()) if 'sha256' in item]
        for actual, other in zip(results,expected,strict=True):
            keys = ('q','variables','rows','degree','content','terms','largest','sha256')
            assert all(actual[key]==other[key] for key in keys)
    print(json.dumps(results,indent=2))


if __name__=='__main__':
    main()
