"""Finite residue signs and truncated logarithms for the local conic argument."""
from fractions import Fraction
from math import comb, isqrt

def isprime(n):
    return n >= 2 and all(n%d for d in range(2, isqrt(n)+1))

def signs(bound):
    cases=0
    for p in range(23,bound+1):
        if not isprime(p):
            continue
        residues={x*x%p for x in range(1,p)}
        for R in range(1,p):
            pairs=set()
            for s in range(p):
                a=(s*s+R)%p
                b=(s*s-R)%p
                if a and b:
                    pairs.add((a in residues,b in residues))
            assert len(pairs)==4
            cases+=1
    print(cases,"nonzero finite-field parameters have all four sign patterns")

def val(p,x):
    if not x:
        return float("inf")
    def exponent(n):
        d=0
        while n%p==0:
            n//=p
            d+=1
        return d
    x=Fraction(x)
    return exponent(x.numerator)-exponent(x.denominator)

def jets():
    # Integrate the invariant differential (1+4Dz^4)^(-1/2) term by term.
    def logarithm(z):
        return sum(Fraction(comb(2*i,i)*(-D)**i,4*i+1)*z**(4*i+1)
                   for i in range(4))
    n=0
    for p in (23,31,41,47,71):
        for rho in (r for r in range(p) if (r*r-2)%p==0):
            D=(3-rho)**2
            assert D%p
            for X in (Fraction(3,2),Fraction(-11,7),Fraction(2),Fraction(-1)):
                for depth in (1,2,4,8):
                    z=Fraction(3*p**depth,5)
                    target=X*logarithm(z)
                    y=X*z
                    for _ in range(2):
                        # Truncate each p-adic approximation at depth 12d.
                        y=y+target-logarithm(y)
                        N=p**(12*depth)
                        y=Fraction(y.numerator*pow(y.denominator,-1,N)%N)
                    assert val(p,logarithm(y)-target)>=12*depth
                    assert val(p,y)==depth
                    assert val(p,1/z-X/y)>=3*depth
                    n+=1
    print(n,"two-slot input and slope checks for truncated logarithms")

if __name__=="__main__":
    signs(257)
    jets()
