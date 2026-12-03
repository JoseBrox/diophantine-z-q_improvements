#!/usr/bin/env python3
"""Exact clipped all-depth charge checks over Q(sqrt(2)). Standard library only."""
from fractions import Fraction as F
from math import gcd, lcm
from random import Random
from functools import lru_cache

ZERO=(F(0),F(0)); ONE=(F(1),F(0))
def K(a=0,b=0): return (F(a),F(b))
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def sub(a,b): return add(a,neg(b))
def mul(a,b): return (a[0]*b[0]+2*a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def scale(a,b): return (a[0]*b,a[1]*b)
def norm(a): return a[0]**2-2*a[1]**2
def div(a,b):
    n=norm(b)
    assert n
    return scale(mul(a,(b[0],-b[1])),1/n)
def sq(a): return mul(a,a)
def den(a): return lcm(*(x.denominator for x in a))
def integral(a): return den(a)==1

def affine(S,Y):
    d=add(S,Y)
    assert d!=ZERO
    alpha=div(sq(S),d)
    gamma=div(mul(S,Y),d)
    assert add(alpha,gamma)==S
    return alpha,gamma

def charge(S,Y,B):
    alpha,gamma=affine(S,Y)
    A=sub(alpha,scale(gamma,B))
    # Independent algebraic identities, including the inverse when B != -1.
    assert mul(A,add(S,Y))==mul(S,sub(S,scale(Y,B)))
    assert A==sub(S,scale(gamma,B+1))
    if B!=-1 and S!=ZERO:
        assert div(mul(S,sub(S,A)),add(A,scale(S,B)))==Y
    return A

def coefficient(S,Y):
    """Return B and period m for integral B with charge(S,Y,B) integral, or None."""
    alpha,gamma=affine(S,Y)
    r,m=0,1
    for a,b in zip(alpha,gamma):
        d=lcm(a.denominator,b.denominator)
        aa,bb=int(a*d),int(b*d)
        g=gcd(bb,d)
        if aa%g: return None
        n=d//g
        if n==1: continue
        s=(aa//g)*pow(bb//g,-1,n)%n
        h=gcd(m,n)
        if (s-r)%h: return None
        k=n//h
        t=0 if k==1 else ((s-r)//h)*pow(m//h,-1,k)%k
        r=(r+m*t)%lcm(m,n)
        m=lcm(m,n)
    assert integral(charge(S,Y,F(r)))
    assert integral(charge(S,Y,F(r+m)))
    return r,m

def vi(n,p):
    if n==0: return float('inf')
    n=abs(n); d=0
    while n%p==0: n//=p; d+=1
    return d

def v(a,p):
    if a==0: return float('inf')
    return vi(a.numerator,p)-vi(a.denominator,p)
@lru_cache(None)
def sqrtmod(p): return next((r for r in range(p) if r*r%p==2%p),None)
def valuations(a,p):
    if a==ZERO: return (float('inf'),float('inf')) if p!=2 and sqrtmod(p) is not None else (float('inf'),)
    if p==2: return (F(v(norm(a),2),2),)
    r=sqrtmod(p)
    if r is None: return (min(v(a[0],p),v(a[1],p)),)
    d=den(a); A,B=(int(t*d) for t in a); w=vi(d,p)
    nn=A*A-2*B*B
    # A and B integers; their norm valuation bounds both split-slot valuations.
    bound=vi(nn,p)
    out=[]
    for r0 in (r,(-r)%p):
        x=r0; mod=p; k=0
        while (A+B*x)%mod==0:
            k+=1
            assert k<=bound
            x+=((-((x*x-2)//mod)*pow(2*x,-1,p))%p)*mod
            mod*=p
        out.append(k-w)
    assert sum(out)==v(norm(a),p)
    return tuple(out)

D=K(11,-6)
R=(K(1,1),K(0,2))
P=(K(F(57,8),F(-7,2)),K(F(-165,8),F(417,32)))
def oncurve(P):
    if P is None: return True
    x,y=P
    return sq(y)==sub(mul(sq(x),x),mul(D,x))
def plus(P,Q):
    if P is None: return Q
    if Q is None: return P
    x,y=P; z,w=Q
    if x==z:
        if add(y,w)==ZERO: return None
        assert y==w
        t=div(sub(scale(sq(x),3),D),scale(y,2))
    else: t=div(sub(w,y),sub(z,x))
    xx=sub(sub(sq(t),x),z)
    yy=sub(mul(t,sub(x,xx)),y)
    return xx,yy
@lru_cache(None)
def multiple(n):
    assert n>0
    if n==1: return P
    H=multiple(n//2)
    H=plus(H,H)
    if n%2: H=plus(H,P)
    assert oncurve(H)
    return H

def trial_primes(n):
    """Only used on the small source-point denominators in the fixtures."""
    if n==1: return []
    out=[]
    p=2
    while p*p<=n:
        if n%p==0:
            out.append(p)
            while n%p==0:n//=p
        p+=1 if p==2 else 2
        if p>100000 and n>1: raise AssertionError('large factor in fixture')
    if n>1:out.append(n)
    return out

def local_checks(S,Y,B,primes):
    A=charge(S,Y,B)
    C=lcm(B.denominator,den(A))
    checked=0
    for p in primes:
        for s,y,a in zip(valuations(S,p),valuations(Y,p),valuations(A,p)):
            deficit=max(0,min(0,y)-min(0,s))
            assert v(F(C),p)>=deficit
            if B.denominator==1 and integral(A) and s<0:
                assert y<=s
            if s<0 and y>s:
                # Check the proof's explicit alternatives, not only the conclusion.
                assert v(B,p)<=s-y or a==s
            checked+=1
    return checked

def main():
    rng=Random(20261203)
    primes=(2,3,5,7,11,13,17,23,31,41)
    random_slots=0; brute_cases=0; canonical=0; successes=0
    for i in range(600):
        S=K(F(rng.randrange(-40,41),rng.randrange(1,18)),F(rng.randrange(-40,41),rng.randrange(1,18)))
        Y=K(F(rng.randrange(-40,41),rng.randrange(1,18)),F(rng.randrange(-40,41),rng.randrange(1,18)))
        if ZERO in (S,Y,add(S,Y)): continue
        B=F(rng.randrange(-30,31),rng.randrange(1,25))
        random_slots+=local_checks(S,Y,B,primes)
        sol=coefficient(S,Y)
        if sol:
            successes+=1
            random_slots+=local_checks(S,Y,F(sol[0]),primes)
    # Small rational coefficients: independent exhaustive search over full periods.
    for a in range(-4,5):
        for b in range(1,5):
            for c in range(-4,5):
                for d in range(1,5):
                    S,Y=K(F(a,b)),K(F(c,d))
                    if ZERO in (S,Y,add(S,Y)):continue
                    al,ga=affine(S,Y)
                    M=lcm(den(al),den(ga))
                    brute=[r for r in range(M) if integral(charge(S,Y,F(r)))]
                    sol=coefficient(S,Y)
                    assert (sol is not None)==bool(brute)
                    if sol:
                        r,m=sol
                        assert brute==list(range(r,M,m))
                    brute_cases+=1
    # Simultaneous deep-pole preparation, including split and ramified places.
    for i in range(160):
        d=lcm(*(p**rng.randrange(0,3) for p in (2,3,5,7,17)))
        S=K(F(rng.randrange(1,30),d),F(rng.randrange(-15,16),d))
        # Y is a unit numerator over a denominator at least four times as deep.
        ps=trial_primes(d)
        D0=1
        for p in ps:D0*=p
        Y=K(F(1+rng.randrange(1,12)*D0,d**3*D0),F(rng.randrange(0,3)*D0,d**3*D0))
        if add(S,Y)==ZERO:continue
        for p in ps:
            for s,y in zip(valuations(S,p),valuations(Y,p)):
                assert y<min(s,0) and y<=2*min(s,0)
        sol=coefficient(S,Y)
        assert sol is not None
        random_slots+=local_checks(S,Y,F(sol[0]),primes)
        canonical+=1
    assert oncurve(R) and oncurve(P) and plus(R,R)==P
    # Exact carrier-point fixtures, including an actual even-depth deficit.
    actual=0; actual_complete=0; failures=0; even_deficit=0
    for c in (1,2):
        x=multiple(c)[0]; S=sq(x)
        ps=trial_primes(den(S))
        
        for j in (1,2,3,4,8,16,32):
            Y=multiple(j)[0]
            if add(S,Y)==ZERO:continue
            expected=False
            for p in ps:
                for s,y in zip(valuations(S,p),valuations(Y,p)):
                    if s<0 and y>s:
                        expected=True
                        if (F(-s)/4).denominator==1 and int(F(-s)/4)%2==0 and p!=2:
                            even_deficit+=1
            sol=coefficient(S,Y)
            if expected:
                assert sol is None
                failures+=1
            if sol:
                actual_complete+=1
                random_slots+=local_checks(S,Y,F(sol[0]),tuple(set(primes)|set(ps)))
            actual+=1
    # Split-slot ties can require incompatible residue classes.
    assert coefficient(K(F(1,289)),K(F(2,289),F(1,289))) is None
    # An actual even-depth deficit on the cyclic carrier.
    for p in (3,5,17,23,31,41):
        x=multiple(2)[0]
        if any(s == -2 for s in valuations(x,p)):
            S=sq(multiple(2*p)[0]); Y=P[0]
            for s,y in zip(valuations(S,p),valuations(Y,p)):
                if s<0 and y>s and (F(-s)/4).denominator==1 and int(F(-s)/4)%2==0:
                    even_deficit+=1
            assert coefficient(S,Y) is None
            actual+=1; failures+=1
            break
    assert even_deficit>0
    # Force cofinal local preparation for c=1 at its unique denominator prime 2.
    S=sq(P[0]); assert trial_primes(den(S))==[2]
    for j in (32,64):
        Y=multiple(j)[0]
        assert all(y<=2*min(s,0) for s,y in zip(valuations(S,2),valuations(Y,2)))
        sol=coefficient(S,Y); assert sol is not None
        actual_complete+=1
        random_slots+=local_checks(S,Y,F(sol[0]),primes)
        actual+=1
    print(f'PASS: {random_slots} exact local slot inequalities; {brute_cases} exhaustive CRT periods; {canonical} deep synthetic completions; {actual} cyclic fixtures ({actual_complete} complete, {failures} deficit rejections, {even_deficit} even-depth deficit slots)')
if __name__=='__main__':main()
