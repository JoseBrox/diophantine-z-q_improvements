#!/usr/bin/env python3
"""Exact specialization tests of localized finite-character selector."""
from itertools import product
import sympy as s

z=s.Symbol('z'); Y=s.Symbol('Y')

def comp(f):
    p=s.Poly(f,z).monic(); n=p.degree(); M=s.zeros(n)
    for i in range(n-1):M[i+1,i]=1
    for i in range(n):M[i,n-1]=-p.nth(i)
    return M

def mat_eval(f,M):
    R=s.zeros(M.rows); I=s.eye(M.rows)
    for c in s.Poly(f,z).all_coeffs():R=R*M+c*I
    return R

def test(gens,basis,G,expected):
    n=G.rows; d=len(gens); L=1+d*(n*(n-1)//2+n)
    B=s.Matrix([[(G*u*v).trace() for v in basis] for u in basis])
    r0=B.rank(); accepted=0; zero_l=0; collision_l=0; tested=0
    for l in range(1,L+1):
        lam=G*(s.eye(n)+sum((l**(i+1)*v for i,v in enumerate(gens)),s.zeros(n)))
        # Delta and rank tests, including wrong rank branches.
        tr=[None]+[(lam**k).trace() for k in range(1,2*n)]
        nonzero=s.Poly(lam.charpoly(z).as_expr(),z).sqf_part()
        if nonzero.eval(0)==0: nonzero=nonzero.exquo(s.Poly(z,z))
        distinct=nonzero.degree()
        if distinct<r0: collision_l+=1
        if lam.rank()<G.rank(): zero_l+=1
        for r in range(1,n+1):
            if r0>r:continue # sum of squared (r+1)-minors is nonzero
            H=s.Matrix(r,r,lambda i,j:tr[i+j+1]); D=H.det()
            if not D:
                assert (-s.eye(n)).det()!=0; continue
            assert r==r0==distinct
            # Exact rational eigenvalues, equivalent to determinant roots.
            roots=s.Poly(lam.charpoly(z).as_expr(),z).ground_roots()
            for u in roots:
                if u:
                    y=1/(D*u)
                    assert (D*y*lam-s.eye(n)).det()==0
                    accepted+=1
            tested+=1
    assert bool(accepted)==expected
    return tested,accepted,zero_l,collision_l

fixtures=[
 ((z-1)**2*(z+2)*(z*z+1),1,True),
 ((z-1)**2*(z+2)*(z*z+1),(z-1)*(z+2),False),
 ((z-1)**2*(z+2)*(z*z+1),z*z+1,True),
 ((z*z+1)**2,1,False),
 ((z-1)**4,0,False),
 ((z-1)**4,z-1,False),
 ((z-1)**4,z+1,True),
 ((z+1)*(z-2),1,True),
 ((z*z-2)*(z*z-3),z*z-2,False),
]
total=[0,0,0,0]
for f,g,expected in fixtures:
    M=comp(f); G=mat_eval(g,M); basis=[M**i for i in range(M.rows)]
    result=test([M],basis,G,expected)
    total=[a+b for a,b in zip(total,result)]
# A two-generator tower, including nonreduced and complex characters.
for f,h,gfun,expected in [
 (z*z-1,(z-1)**2,lambda A,B:A+B,True),
 (z*z+1,(z-1)**2,lambda A,B:B,False),
 (z*z-1,z*z-1,lambda A,B:A-B,True),
]:
    A0,B0=comp(f),comp(h)
    A=s.kronecker_product(A0,s.eye(B0.rows)); B=s.kronecker_product(s.eye(A0.rows),B0)
    basis=[A**i*B**j for i,j in product(range(A0.rows),range(B0.rows))]
    result=test([A,B],basis,gfun(A,B),expected)
    total=[a+b for a,b in zip(total,result)]
print('specializations',len(fixtures)+3,'rank/separation branches',total[0],
      'rational selector roots checked',total[1],
      'zero-rank drops',total[2],'collision-or-zero menus',total[3])
print('PASS: selected guards, rationality, nilpotents, collisions and wrong rank branches.')
