#!/usr/bin/env python3
"""Exact mod-11 shift restriction for the positive-dimensional exact-slope cosets."""

from itertools import permutations
import json
from isogenous_guards11 import Residue, add, constants, formal_direction


def main():
    p = 11
    rho, theta, D, a, b = constants(p)
    t = Residue(*formal_direction()['tenth_parameter_divided_by_11'], p)
    R = (a, a*b)
    neg_R = (a, -a*b)
    T0 = (rho*0, rho*0)
    points = [None]
    for _ in range(10):
        points.append(add(points[-1], R, D))
    assert points[10] is None and points[5] == T0
    rows = {}
    for h in range(10):
        H = points[h]
        if h in (0, 1):
            continue
        x, y = H
        W = (y+a*b)/(x-a) if h != 9 else (3*x*x-D)/(2*y)
        triple = (H, points[(1-h)%10], neg_R)
        row = []
        for i,k in permutations(range(3), 2):
            U, negative_A = triple[i], triple[k]
            if U == T0:
                kk = negative_A[0]
                leading = ((1+theta)*(W*kk-2*negative_A[1])/(-D*t*t)).trace()
                assert leading
                row.append('pole')
            else:
                T = (W*negative_A[0]-2*negative_A[1])/U[0]
                row.append(((1+theta)*T-theta*W).trace())
        rows[h] = row
    formal = ((1/t).trace(), (theta/t).trace(), ((1+theta)/(a*t**3)).trace())
    assert all(formal)
    residues = sorted({v for row in rows.values() for v in row if isinstance(v,int)})
    assert residues == [0,1,2,3,4,6,9,10]
    print(json.dumps(dict(prime=p, permutations=list(permutations(range(3),2)), formal_leads=formal,
                          rows=rows, finite_residues=residues,
                          excluded_kappa_residues=sorted({-r%p for r in range(p) if r not in residues})),
                     indent=2))


if __name__ == '__main__':
    main()
