"""Finite witness for the auxiliary Frobenius and exact checks of the norm identities."""
from fractions import Fraction as F
from math import isqrt
ell,eta,sigma,rho,root = 337,26,45,119,29
assert all(ell%d for d in range(2,isqrt(ell)+1))
assert ell%8==1 and (eta*eta%ell,sigma*sigma%ell,rho*rho%ell)==(2,3,7)
assert pow(rho,(ell-1)//2,ell)==ell-1
assert pow(root,4,ell)==rho*(2+sigma)*pow(3-eta,-1,ell)%ell==255
lam=root*root%ell
assert ((3-eta)*lam**4-4*rho*lam**2+3+eta)%ell==0
for r in (F(1,3),F(2,5),F(2,7)):
    u=(1+2*r*r)/(1-2*r*r)
    v=2*r/(1-2*r*r)
    assert u*u-2*v*v==1
    C=-4*v*(u-3*v)
    assert 3+C==3*(u*u+2*v*v)-4*u*v
    for m,d in ((1,7),(3,-1),(7,0),(12,4)):
        L2=m*m-ell*d*d
        M,V=m*(u-3*v),m*v
        a=M*M+7*V*V-ell*d*d
        h=2*M*V
        assert (3*a+7*h, a+3*h)==(3*L2+C*m*m,L2)
print('Auxiliary prime 337, fourth-power witness and two norm identities passed.')

# A concrete Frobenius prime for all of the original small-place conditions.
from math import prod, gcd
ell,eta,sigma,rho,nu=9919849,3383579,4947625,1286579,3360311
small=[p for p in range(2,38) if all(p%d for d in range(2,isqrt(p)+1))]
assert all(ell%d for d in range(2,isqrt(ell)+1))
assert ell%8==1 and all(pow(p,(ell-1)//2,ell)==1 for p in small)
assert (eta*eta%ell,sigma*sigma%ell,rho*rho%ell)==(2,3,7)
assert pow(rho,(ell-1)//2,ell)==ell-1
assert pow(nu,4,ell)==rho*(2+sigma)*pow(3-eta,-1,ell)%ell==3615225
# Construct t0 by CRT, with least nonnegative residues for reproducibility.
t0,modulus=1,2
for p in small[1:]+[ell]:
    r=1 if p==ell else next(x for x in range(p) if (x*x-ell)%p==0)
    t0+=modulus*((r-t0)*pow(modulus,-1,p)%p)
    modulus*=p
if t0<=isqrt(ell):
    t0+=modulus
L0=(t0*t0-ell)//4
assert 4*L0==t0*t0-ell and all(L0%p==0 for p in small)
d=2*L0*t0
assert gcd(d,ell)==1
lam=nu*nu%ell
h=-4*pow((nu-1)**2,-1,ell)%ell
e=d*((lam-1)*h*pow(4*eta*d,-1,ell)%ell)
a1,c1=ell*d*d-2*e*e-1,ell*d*d-2*e*e+1
q=a1*a1-8*e*e
assert q==c1*c1-4*ell*d*d and gcd(q,d*ell)==1
assert ((a1+2*eta*e)%ell,(a1-2*eta*e)%ell)==(lam*h%ell,h)
u=F(a1*a1+8*e*e,q)
v=F(4*a1*e,q)
C=-4*v*(u-3*v)
D=q*q*((u-3*v)**2-7*v*v)
assert u*u-2*v*v==1 and C and D.denominator==1 and gcd(int(D),t0)==1
assert (3+C.numerator*pow(C.denominator,-1,ell)-2*rho)%ell==0
print('Full small-prime fixture: ell =',ell,'and t0 =',t0)
print('All modular choices, integer denominator and Pell norm identities passed.')
