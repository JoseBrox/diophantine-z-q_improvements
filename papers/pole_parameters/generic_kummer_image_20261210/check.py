#!/usr/bin/env python3
"""Exact symbolic identities and finite ramification-budget regressions."""
import sympy as s
import json

def main():
    A,B,t,k,T,Y,Z,w,x,y = s.symbols("A B t k T Y Z w x y")
    C=B-A
    a=t*(2*(A+B)*t-4)
    d=C**2*t**4
    rad=t*(k**4+(2*(A+B)*t-4)*k**2+C**2*t**2)
    Y0=(k+C*t/k)/2
    Z0=(k-C*t/k)/2
    w0=T/(2*t*k)
    assert s.cancel(4*t*k*k*(Y0**2-1-t*(w0**2-A))-(rad-T*T)) == 0
    assert s.cancel(4*t*k*k*(Z0**2-1-t*(w0**2-B))-(rad-T*T)) == 0
    assert s.factor((t*k*T)**2-(t*k*k)*((t*k*k)**2+a*t*k*k+d)) == s.factor(t*t*k*k*(T*T-rad))
    Delta=16*d*d*(a*a-4*d)
    c4=16*(a*a-3*d)
    assert s.factor(Delta-256*C**4*t**10*(A*t-1)*(B*t-1)) == 0
    assert s.expand(c4).coeff(t,2) == 256
    assert s.factor((x*x+a*x+d).subs(t,1/A)-(x+C/A**2)**2) == 0
    assert s.factor(a+2*C*t*t-4*t*(B*t-1)) == 0
    assert s.factor(a-2*C*t*t-4*t*(A*t-1)) == 0
    ramification = 0
    for m in range(1,201):
        j=m//2
        assert m-2*j in (0,1)
        assert 10*m-12*j == 4*m+(6 if m%2 else 0)
        ramification+=1
    # Rank-budget identity for all integer counts satisfying the
    # Euler/Riemann-Hurwitz equalities, not a census of actual covers.
    n,ro,re,rA,rB,g,R = s.symbols("n ro re rA rB g R")
    chi=(n+ro)/2
    roots=6*n+4*ro-re-rA-rB
    bound=s.expand(10*chi+2*g-2-roots)
    assert s.expand(bound-(-n+ro+re+rA+rB+2*g-2))==0
    assert s.expand(bound.subs(2*g-2,n-ro-re-rA-rB+R)-R)==0
    print(json.dumps(dict(symbolic_identity_checks=10, ramification_indices=ramification,
                          rank_budget_identity=True), sort_keys=True))

if __name__ == "__main__":
    main()
