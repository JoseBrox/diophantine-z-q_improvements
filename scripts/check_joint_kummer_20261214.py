"""Exact local matrix and Kummer identities; no search on detector fibers."""
from fractions import Fraction as Q
from itertools import product
import json
import sympy as S


def vp(x, p):
    if not x:
        return float('inf')
    n, d = abs(x.numerator), x.denominator
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    while d % p == 0:
        d //= p
        v -= 1
    return v


def power(p, e):
    return Q(p)**e


def matrix_checks():
    count = survivors = zero_cases = 0
    for p, s, b, r, v in product((5, 7, 11, 13), range(-3,4), range(-3,4),
                                 (*range(-4,5), None), (*range(-4,5), None)):
        e = s+b
        if e % 2 == 0:
            continue
        A, B = power(p,s), power(p,b)
        P, T = 1/A, 4/B
        R = Q(0) if r is None else power(p,r)
        V = Q(0) if v is None else 2*power(p,v)
        G, Y = (P*R*R-B*V*V)/(-3), (A*V*V-T*R*R)/(-3)
        H = 1-2*R*V+G*Y
        assert A*G+B*Y == R*R and T*G+P*Y == V*V
        count += 1
        h = vp(H,p)
        if H and h % 2:
            continue
        survivors += 1
        m = max(abs(s),abs(b))
        assert vp(R,p)>Q(e,4) and vp(V,p)>-Q(e,4)
        assert vp(G,p)>Q(b-s,2) and vp(Y,p)>Q(s-b,2)
        assert all(vp(z,p)>-m for z in (R,V,G,Y))
        assert [vp(z,p) for z in (A,B,P,T)].count(-m)==1
        # All coefficients are units, so this affine closure cannot hold.
        assert T != A+B+P+R+V+G+Y+1
        if R==0 or V==0:
            zero_cases += 1
    return dict(profiles=count, even_or_zero_score=survivors, zero_output_profiles=zero_cases)


def kummer_checks():
    j,c,t=S.symbols('j c t', nonzero=True)
    a=j*(10*j*c*c-4); d=9*j**4*c**4
    delta=16*d*d*(a*a-4*d)
    assert S.expand(delta-20736*j**10*c**8*(j*c*c-1)*(4*j*c*c-1))==0
    xp=-j*j*c*c; yp2=-4*j**5*c**4
    assert S.expand(xp*(xp*xp+a*xp+d)-yp2)==0
    assert S.cancel((xp*xp-d)**2/(4*yp2)+4*j**3*c**4)==0
    assert S.limit(delta/c**12,c,S.oo)==82944*j**12
    c0=2*t/(1+3*j*t*t); b=j*c0*c0
    z=(1-3*j*t*t)/(1+3*j*t*t)
    assert S.cancel(z*z-1+3*b)==0
    k=1+z; x=b*k*k; y=2*b*x
    assert S.cancel(y*y-x*(x*x+b*(10*b-4)*x+9*b**4))==0
    fixtures=[]
    for J in (7,7*17,7*17*41,7*73):
        for depth in (1,2,3):
            primes=(2,3,5,7,11,13,17,19,23,29,31,37,41,73)
            n=1
            for p in primes:
                if J%p:
                    n*=p**depth
            # denominator prime to all selected primes, with t small at infinity
            q=Q(n,n*n*7*17*41*73+1)
            C=2*q/(1+3*J*q*q); B=J*C*C
            Z=(1-3*J*q*q)/(1+3*J*q*q)
            assert Q(0)<B<Q(1,4) and Z*Z==1-3*B
            assert B==J*C*C and S.integer_nthroot(B.denominator,2)[1]
            for p in primes:
                if J%p==0:
                    assert vp(B,p)==1
                else:
                    assert vp(B,p)>=2*depth
            K=1+Z; X=B*K*K; Y=2*B*X
            assert X and Y and Y*Y==X*(X*X+B*(10*B-4)*X+9*B**4)
            fixtures.append([J,depth])
    return dict(symbolic_checks=6, prepared_fixtures=fixtures)

if __name__=='__main__':
    print(json.dumps(dict(matrix=matrix_checks(),kummer=kummer_checks()),indent=2,sort_keys=True))
