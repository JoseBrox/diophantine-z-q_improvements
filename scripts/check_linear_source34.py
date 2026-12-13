#!/usr/bin/env python3
"""Exact algebra checks for docs/audits/linear_source34_20261213.md.

These check the linear system and contact-pencil calculations, not the
conditional height theorems or the rational-point recurrence argument.
"""
from itertools import product
import sympy as sp

G = sp.Symbol('Gamma', nonzero=True)
# r/W, e/W, w/W in the basis (1/y, x/y, x**2/y).
change = sp.Matrix([[-G, 0, 1], [0, 2*G, 0], [G/2, 0, sp.Rational(1,2)]])
assert sp.factor(change.det()) == -2*G**2
assert change[2, :] + change[0, :]/2 == sp.Matrix([[0, 0, 1]])
# At O, T_0 and either nonzero two-torsion point, respectively.
orders = [(-2,-3), (2,1), (0,1)]
assert [tuple(i*a-b for i in range(3)) for a,b in orders] == [(3,1,-1),(-1,1,3),(-1,-1,-1)]
# Model evaluation maps, after choosing bases. Kernel dimensions are
# unchanged by invertible row and column transformations.
for l1,l2 in product([False, True], repeat=2):
    E = [sp.diag(1,1,1,int(not l)) for l in (l1,l2)]
    assert 16-sp.kronecker_product(*E).rank() == 4*int(l1)+4*int(l2)-int(l1 and l2)

A,P,F,h,z = sp.symbols('A P F h z')
coords = (A,P,F,h)
a = (1,3,7)
N1,N2,N3 = [i*A+P/sp.Integer(i)+h for i in a]
S = 4*A*P+F**2-h**2
pencil1,pencil2 = A*N3,N1*N2
base = [(0,-i,s,1) for i in a[:2] for s in (-1,1)] + [(1,i*a[2],s*(i-a[2]),-(i+a[2])) for i in a[:2] for s in (-1,1)]
assert len(set(base)) == 8
J=sp.Matrix([S,pencil1,pencil2]).jacobian(coords)
for pt in base:
    sub = dict(zip(coords,pt))
    assert all(v.subs(sub)==0 for v in (S,pencil1,pencil2))
    assert J.subs(sub).rank() == 3
# Rescale beta by kappa. Exhibit a smooth fiber:
# the binary determinant has a simple root at infinity (degree 3 in z)
# and three distinct finite roots.
M0=sp.hessian(S,coords)/2
M1=sp.hessian(2*pencil1-pencil2,coords)/2
det=sp.Poly((M0+z*M1).det(),z)
assert det.degree()==3 and sp.gcd(det,det.diff()).degree()==0
assert sp.expand(det.as_expr()+(11*z-42)*(24*z**2-11*z+42)/441)==0
print('smooth fiber beta/kappa = 2; determinant =',sp.factor(det.as_expr()))
# On a generic constant-F conic, beta/kappa has degree 4 in A.
f=sp.Symbol('f')
n=[(2*i*A+1)**2-f**2 for i in a]
beta=sp.cancel(sp.Rational(a[2],4*a[0]*a[1])*n[0]*n[1]/(A**2*n[2]))
num,den=sp.fraction(beta)
assert sp.Poly(num,A).degree()==sp.Poly(den,A).degree()==4
assert sp.gcd(sp.Poly(num,A,domain=sp.QQ.frac_field(f)),sp.Poly(den,A,domain=sp.QQ.frac_field(f))).degree()==0
assert sp.cancel((pencil2/pencil1).subs({F:f,h:1,P:(1-f**2)/(4*A)})) == beta
print('basis, poles, 4 evaluation-map types, 8 transverse base points and degree-4 conic map verified')
