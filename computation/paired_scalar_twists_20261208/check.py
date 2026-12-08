"""Independent exact finite checks of the local replacement and pair-twist maps."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, isqrt

A = 2401
B = 2268945 * 2**20
FORMS = ((A, B), (A-1, B), (32*A+343, 32*B))
PAIRS = tuple(combinations(FORMS, 2))

def vp(z, p):
    z = Q(z)
    if not z:
        raise ValueError('zero has infinite valuation')
    a, b = abs(z.numerator), z.denominator
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    while b % p == 0:
        b //= p
        v -= 1
    return v

def unit2(z):
    z = Q(z) / Q(2)**vp(z, 2)
    return z.numerator * pow(z.denominator, -1, 8) % 8

def R(x, kap):
    return 4*kap*(1+2*x*x*(x*x+3))

def factors(n):
    d = 2
    while d*d <= n:
        e = 0
        while n % d == 0:
            n //= d
            e += 1
        if e:
            yield d, e
        d = 3 if d == 2 else d+2
    if n > 1:
        yield n, 1

# Pair curves are nonsingular; check the scaled abscissa and ordinate identity.
for (a,b),(c,d) in PAIRS:
    assert a*b*c*d != 0 and a*d != b*c
maps = 0
for n,den in product(range(-30,31),range(1,31)):
    x = Q(n,den)
    for (a,b),(c,d) in PAIRS:
        u = b*d*x*x
        rhs = u*(u*u+(a*d+c*b)*u+a*c*b*d)
        lhs = (b*d*x)**2*(a+b*x*x)*(c+d*x*x)
        assert lhs == rhs
        maps += 1

# At good primes the three forms have disjoint positive supports and
# even pole valuations. Include small primes as well as the fixed anchor.
supports = 0
for p,n,den in product((2,3,5,7,11,13,17,19,23,29,31,37,41,193,211,337),range(-12,13),range(1,20)):
    if (2*3*5*7*B*2731722)%p == 0:
        continue
    x = Q(n,den)
    vals = [vp(a+b*x*x,p) for a,b in FORMS]
    if vp(x,p)<0 if x else False:
        assert vals == [2*vp(x,p)]*3
    else:
        assert all(v>=0 for v in vals) and sum(v>0 for v in vals)<=1
    supports += 1

# Local pole profiles at selected S. kappa is positive, 7 mod 8,
# and at each selected odd prime its valuation is one.
profiles = 0
for p in (2,3,5,7,11,13,17,19,193,211,337):
    kap = 7 if p == 2 else next(p*i for i in range(1,8*p) if i%p and p*i%8==7)
    assert kap%8==7 and (p==2 or vp(kap,p)==1)
    for depth in range(1,13):
        for n in range(1,13):
            if n%p == 0:
                continue
            x = Q(n,p**depth)
            r = R(x,kap)
            mu = vp(r,p)
            assert mu == (3 if p==2 else 1)-4*depth < 0 and mu%2
            for v in range(-10,11):
                M = Q(p)**v
                K = M*M/r
                assert vp(K,p)==2*v-mu
                assert vp(1-K,p)==min(0,2*v-mu)
                b0 = r*(1-K)**2
                assert vp(b0,p)<0 and vp(b0,p)%2
                profiles += 1
            assert vp(r,p)<0 and vp(r,p)%2  # M=0
            profiles += 1

# Dyadic unit and depth for integer inputs; M has exact valuation 1.
dyadic = 0
for kap,n,m,den in product((7,15,1055),range(-25,26),range(1,16,2),range(1,16,2)):
    r = R(n,kap)
    M = Q(2*m,den)
    K = M*M/r
    assert vp(r,2)==2 and unit2(r)==7
    assert vp(K,2)==0 and unit2(K)==7 and vp(1-K,2)==1
    assert vp(r*(1-K)**2,2)==4 and unit2(r*(1-K)**2)==7
    dyadic += 1

# Deterministic simultaneous finite/real preparation, independent of BB.
# The explicit rational M approximates sqrt(R) from below and is deep
# at the odd primes of R of odd depth; D is prime to the prepared places.
lifts = 0
for kap,n in product((7,1055),range(-12,13)):
    r = R(n,kap)
    P = 1
    for p,e in factors(r):
        if p != 2 and e%2:
            P *= p**(e//2+1)
    mod = 4*P
    D = 4*mod+1
    m0 = isqrt(r*D*D)
    m = m0-((m0-2*P)%mod)
    M = Q(m,D)
    K = M*M/r
    b0 = r*(1-K)**2
    assert 0 < b0 < 1 and vp(b0,2)==4 and unit2(b0)==7
    assert isqrt(b0.denominator)**2 == b0.denominator
    lifts += 1

# Parity-factor identity and boundary valuations, allowing zero P or Z.
boundaries=0
for p,v,w in product((2,3,5,7,11),[None,-5,-3,-1,1,3,5],[None,-5,-3,-1,1,3,5]):
    P=0 if v is None else Q(p)**v
    Z=0 if w is None else -Q(p)**w
    X=1-P*Z
    assert X+P-Z==(1+P)*(1-Z)
    assert X-P+Z==(1-P)*(1+Z)
    assert vp(X+P-Z,p)==vp(X-P+Z,p)
    boundaries += 1

print(dict(pair_maps=maps, support_profiles=supports, pole_profiles=profiles,
           dyadic_profiles=dyadic, exact_lifts=lifts, projective_boundaries=boundaries))

# Independent check of elimination of the R register using the old Y2 row.
affine = 0
for n,den,kap in product(range(-30,31),range(1,31),(7,1055)):
    x=Q(n,den)
    X=x*x
    Y2=(A+B*X)**2
    D=B*B
    assert D*R(x,kap)==4*kap*((D-2*A*A)+(6*D-4*A*B)*X+2*Y2)
    affine += 1
print(dict(affine_pole_elimination=affine))
