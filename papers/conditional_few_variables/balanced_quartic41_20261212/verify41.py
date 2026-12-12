#!/usr/bin/env python3
"""Exact 41-variable compiler and test fixtures. No anchor is certified here."""
from functools import reduce
from itertools import product
import json
from hashlib import sha256
from math import gcd, isqrt, lcm
from pathlib import Path
from random import Random
import sys
from sympy import Matrix, Poly, QQ, Rational as Rat, ZZ, expand, invert, symbols
from sympy.polys.rings import ring

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "smooth_quartic42_20261212"))
from check import (C0, FIELD, FIXTURES, RHO, chart_basis, contact_forms, contact_rows,
                   modular_evaluation, pole_rows, require, square_sum)
from check3 import SCALES

X, X2 = symbols("X X2")
pairs = symbols("S0 S1 T0 T1 A0 A1 s0 s1 t0 t1 h0 h1 w0 w1 a0 a1 z0 z1")
F, Zc, Tc, Q, u = contact = symbols("F Zc Tc Q u")
M, R, Y0, Y1, B0, B1, G1, G, Tp = gate = symbols("M R Y0 Y1 B0 B1 G1 G Tp")
Pp, Qp, pp, qp, Kp, Up, Vp = pole = symbols("Pp Qp pp qp Kp Up Vp")
coords = (X, X2, *pairs, *contact, *gate, *pole)
S, T, A, s, t, h, w, a, z = (x+RHO*y for x,y in zip(pairs[::2], pairs[1::2]))
a0, b, D = 1+RHO, 4-2*RHO, 11-6*RHO
B, E, V = A+S+T, -A-T-b, S+A+b
p = h+s+t


def components(f):
    r = Poly(f, RHO).rem(FIELD)
    return r.nth(0), r.nth(1)


def norm(f):
    x, y = components(f)
    return x*x-2*y*y


def trace(f):
    return 2*components(f)[0]


def rows(fix, prime):
    q, q1 = fix["q"], fix["qPrime"]
    k = (q*q1)**2
    weight = (fix["lambdaA"]+RHO*fix["lambdaB"])/fix["lambdaDen"]
    raw = {"square":X2-X**2}
    for name,row in (("ref", A*B-a0), ("inverse", E*V-a0+b*b), ("secant", a-h*p),
                     ("chord", D*(h+p)*w-(s-t)*h+t*t), ("recip", z-w*(s-t-D*w)),
                     ("scale", a*z-X2**2)):
        for i,c in enumerate(components(row)):
            raw[name+str(i)] = c
    raw["source"] = q*q*q1*F-fix["B"]-8*(k*prime**2*X2**2+
                                      prime*(trace(weight*(a-D*z))+6*k*X2))
    L, chart = contact_rows(F, Zc, Tc, Q, u, q)
    raw.update(chart)
    c0,c1 = components(s+h-A-B-b)
    raw.update({"nonzero":u*M-norm(E), "balance":R-M-norm(A)-2*norm(B),
                "C0":u*Y0-c0**2, "C1":u*Y1-c1**2,
                "B0":B0-Y0-R**2, "B1":B1-Y1-trace(p-B)**2,
                "G1":G1-B1**2, "denominator":G-B0**2-u*G1-2*u**2,
                "gate":(Tp-u)*G-1, "pole1":pp**2-7*u*Pp, "pole2":qp**2-7*u*Qp})
    raw.update(pole_rows(L,u,Tp,Pp,Qp,Kp,Up,Vp))
    return raw


def compiler(fix, prime):
    field_ring = ring(coords, QQ)[0]
    integral = ring(coords, ZZ)[0]
    quadrics = {}
    for name, row in rows(fix, prime).items():
        poly = field_ring.from_expr(row)
        den = lcm(*(c.denominator for c in poly.values()))
        quadrics[name] = integral.from_dict({m:int(c*den) for m,c in poly.items()})
    require(len(quadrics) == 31 and all(row and max(map(sum,row)) <= 2
                                      for row in quadrics.values()), "quadratic ledger")
    result = square_sum(quadrics.values())
    require(result == dict(sum((r**2 for r in quadrics.values()), integral.zero)), "two expansions")
    require(len(coords) == 41 and len({i for m in result for i,x in enumerate(m) if x}) == 41,
            "actual coordinates")
    require(max(map(sum,result)) == 4 and result[(4,)+(0,)*40] ==
            reduce(gcd, result.values(), 0) == 1, "primitive quartic")
    return quadrics, result


def zero_tests(fix, prime, xy):
    # Adjust the additive source coefficient only for a separate, soluble
    # fixture. A square physical scale permits a simple explicit pole lift.
    q, q1 = fix["q"], fix["qPrime"]
    x,y = map(lambda t:Rat(*t),xy)
    frame = Matrix([1,x,y,x*y])
    g,f,zc,tc = chart_basis()*frame
    fix = dict(fix, B=q*q*q1*f/g-16*prime*Rat(fix["lambdaA"],fix["lambdaDen"]))
    L = (5-x-y)/g
    l1,l2,_,l4 = contact_forms(frame/g)
    Q0 = l1*l2/L
    u0 = 5*q*C0*Q0*(Q0+3*l4+l1)/L
    scale = 7*u0*L
    root = Rat(isqrt(int(scale.p)), isqrt(int(scale.q)))
    require(root*root == scale and scale, "square scale")
    inv = invert(Poly(b,RHO,domain=QQ),FIELD).as_expr()
    Ac,Br = (-a0+3-RHO)*inv, (-a0-3+RHO)*inv
    residuals = rows(fix,prime)
    for ps in (1, -3, Rat(4,7), 1+RHO):
        hs = invert(Poly(ps,RHO,domain=QQ),FIELD).as_expr()
        point = [0,Br-Ac,Ac,ps+1,-hs-1,hs,0,1,0]
        vals = [0,0,*[v for term in point for v in components(term)],f/g,zc/g,tc/g,Q0,u0]
        M0 = norm(-Br-b)/u0
        rr = M0+norm(Ac)+2*norm(Br)
        c0,c1 = components(ps+1+hs-Ac-Br-b)
        J = trace(ps-Br)
        A0,A1 = c0**2/u0,c1**2/u0
        b0,b1 = A0+rr**2,A1+J**2
        den = b0**2+u0*b1**2+2*u0**2
        tp = u0+1/den
        vals.extend([M0,rr,A0,A1,b0,b1,b1**2,den,tp,L,L,root,root,1,1,tp**2-scale])
        assignment = dict(zip(coords,vals,strict=True))
        for name, row in residuals.items():
            require(expand(row.xreplace(assignment)) == 0, "zero fixture "+name)
    return 4


def gate_tests():
    simple = inert = parity = 0
    for r,j,c,d in product(range(-6,7), repeat=4):
        orders = (4*r, 4*j+1, 4*c-2, 4*d-1)
        require(len(set(t%4 for t in orders))==4, "distinct gate classes")
        require((min(orders)>=0) == (min(r,j)>=0 and min(c,d)>0), "simple gate")
        simple += 1
        for mu in (-11,-5,-3,-1,1):
            orders = (4*r,4*j+mu,4*c-2*mu,4*d-mu)
            require(len(set(t%4 for t in orders))==4 and
                    (2*mu not in orders or 2*mu==orders[2]), "inert tie")
            if r<=0:
                require(min(*orders,2*mu)<=0, "inert denominator")
            inert += 1
    for n,e in product(range(-30,31),repeat=2):
        if (n-e)%2:
            continue
        terms = [n,-n,e-1]
        if min(terms)<0:
            require(terms.count(min(terms))==1, "unique negative minimum")
        require((min(terms)>=0)==(n==0 and e>=2), "reference balance")
        parity += 1
    return dict(simple=simple,inert=inert,parity=parity)


if __name__ == "__main__":
    print(json.dumps(gate_tests()))
    from independent41 import FIXTURES as fixtures, polynomial_data
    frames = [((-55,3),(-58,3)),((-10,1),(-194,1)),((-393,7),(262,3))]
    for fix,prime,xy,other in zip(FIXTURES,SCALES,frames,fixtures,strict=True):
        quadrics,quartic = compiler(fix,prime)
        terms = json.dumps(sorted((m, int(v)) for m,v in quartic.items()), separators=(',', ':'))
        require(sha256(terms.encode()).hexdigest() == polynomial_data(other)["sha256_terms"],
                "independent coefficient digest")
        rng = Random(prime)
        for mod in (2,3,fix["q"],fix["qPrime"],prime):
            for _ in range(5):
                xs = [rng.randrange(mod) for _ in coords]
                require(modular_evaluation(quartic,xs,mod)==
                        sum(modular_evaluation(r,xs,mod)**2 for r in quadrics.values())%mod,
                        "modular evaluation")
        print(json.dumps(dict(scale=prime,variables=len(coords),quadrics=len(quadrics),degree=4,
                              monomials=len(quartic),largest=int(max(map(abs,quartic.values()))),
                              content=1,modular_checks=25,adjusted_zeros=zero_tests(fix,prime,xy))))
