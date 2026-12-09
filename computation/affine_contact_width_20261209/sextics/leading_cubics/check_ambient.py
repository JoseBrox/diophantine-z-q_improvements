"""Check every cubic on the limiting ten-plane in each exact coefficient table."""
import argparse
import hashlib
import json
from collections import defaultdict
from itertools import product
from pathlib import Path


DIGESTS = {35: '805b6972d5f94ebd1c7b9f5fb43a1c5c14fe253538c6769d6432f0b1b25a2c28',
           37: '40376eb65e12192b4d5e38dfecd01f8cfc3aa1c32e1d5f71b7709976a358e0a1'}


def evaluate(cubic, linear):
    out = defaultdict(int)
    for coeff, monomial in cubic:
        for choice in product(*(linear.get(i,()) for i in monomial)):
            labels = []
            c = coeff
            for label, scalar in choice:
                c *= scalar
                labels.append(label)
            out[tuple(sorted(labels))] += c
    return {m:c for m,c in out.items() if c}


def check(path):
    raw=path.read_bytes()
    obj=json.loads(raw)
    width=obj['variables']
    assert hashlib.sha256(raw).hexdigest()==DIGESTS[width]
    shift=(width-35)//2
    q=2*shift
    # Linear labels 0..9 are M,z,X,t0,r,Y0,Y1,P0,P1,U, in order.
    assignment={i:[(j,1)] for i,j in [(31+q,0),(32+q,1),(20+shift,2),
        (23+q,3),(29+q,3),(34+q,4),(35+q,4),(12+shift,5),(13+shift,6),
        (16+shift,5),(17+shift,6),(2,7),(3,8),(18+shift,7),(19+shift,8)]}
    assignment[4]=[(5,1),(7,-1)]
    assignment[5]=[(6,1),(8,-1)]
    expected={
        'contact.cubicLeft': {(0,0,0):-1,(0,0,1):3,(0,1,1):-3,(1,1,1):1},
        'contact.cubicRight': {(0,0,0):-1,(0,0,1):-3,(0,1,1):-3,(1,1,1):-1},
        'height.M' if shift else 'height.linearTrace': {(2,2,2): -1728 if shift else -8},
        'gate.squareReciprocal':{(3,3,3):1}, 'contact.ratio':{(4,4,4):1},
        'joint.clearedProduct.0':{(5,5,5):1,(5,6,6):6},
        'joint.clearedProduct.1':{(5,5,6):3,(6,6,6):2},
        'detector.twoLinear.0':{(7,7,7):-98,(7,8,8):-588},
        'detector.twoLinear.1':{(7,7,8):-294,(8,8,8):-196},
        'commonScale.first':{(9,9,9):-7}}
    got={}
    for row in obj['residuals']:
        terms=[(int(t['coefficient']),tuple(t['monomial'])) for t in row['terms'] if len(t['monomial'])==3]
        if not terms:
            continue
        pole_terms=[(c,m) for c,m in terms if 27+q in m]
        if pole_terms:
            assert row['name']=='commonScale.first' and terms==[(-7,(27+q,27+q,30+q))]
            got[row['name']]={(9,9,9):-7}
        else:
            image=evaluate(terms,assignment)
            if image:
                got[row['name']]=image
    assert got==expected, (width, {k:(got.get(k),v) for k,v in expected.items() if got.get(k)!=v})
    print(f'{width}: all ten limiting cubics and every vanished cubic verified')


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('systems',type=Path,nargs='+')
    for path in parser.parse_args().systems:
        check(path)
