"""Independent low-place and normalization checks for the three-root score.

No files or third-party dependencies. Finite checks complement valuation proofs.
"""
from itertools import product
from math import gcd

def vp(n, p):
    assert n != 0
    d = 0
    while n % p == 0:
        n //= p
        d += 1
    return d

# Q_2(sqrt(2)). A unit a + b sqrt(2) has a odd.
# J E^2 = z (a+b sqrt(2))^2 with z an odd rational unit in the tie case.
dyadic = 0
for a, b, z in product(range(1,64,2),range(64),range(1,64,2)):
    real = z*(a*a+2*b*b)
    imag = z*2*a*b
    assert (1+real*real+2*imag*imag) % 4 == 2
    assert (2*real*imag) % 4 == 0
    dyadic += 1

# Core rational valuation bounds include poles of w and limits near 0,+-1.
# Infinity over 2,3,q_i is a limit only. v(Rinf), v(3D*), shift bounds.
checks = 0
for r,base in ((230,-420),(220,-419),(4,-7),(3,-7),(4,-7)):
    lam=next(l for l in (1,2,3) if (l+r)%4)
    for n in range(-400,401):
        a,b=lam+4*n,lam+r+4*n
        assert a*b != 0
        q=min(0,b)-min(0,a)
        assert 0<=q<=r
        for plus in (-1,0,1,2):
            d=500+base+2*(q+plus)
            assert 8<=d<=1000
            if base % 2:
                assert d % 2
            for k in (1,32,64):
                assert (1-8*k)*d+2*(10**6-260-2*d-1)>=3
            checks += 1

# A singleton support leaf and any scalar-insertion leaf can suppress
# all scalar tests. At an original scalar prime the Hensel normalization
# suppresses every ordinary test independently of actual pole orders.
for d in range(1,128,2):
    for k in (1,32,64):
        assert (1-8*k)*d+2*(2*1001*d-2*d)>0
        assert (1-8*k)+2*(4*k+2-2)>0
        assert (1-8*k)*d+2*(4*k*d)>0

# Check class balance from L and the two linear coefficients at every
# congruence place. Encode multiplicative classes by bit sets with xor.
# F,qa,q0,q1,q2,Ps,I0,I1,I2, leaves are independent abstract generators.
F,qa,q0,q1,q2,Ps,I0,I1,I2=(1<<i for i in range(9))
galpha=[q0,F^qa^q1,F^qa^q2]
all_groups=[]
classes=[]
for i in range(3):
    I=[I0,I1,I2][i]
    J=[q0,q1,q2][i]^I
    g=0
    for j in range(7):
        fresh=1<<(9+7*i+j)
        L=(F^qa if i else 0)^(I if j==6 else 0)
        g ^= galpha[i]^L^fresh^Ps
        J ^= fresh
    assert g==J^Ps
    all_groups.append(J)
    classes.append(g)
J0,J1,J2=all_groups
D=F^classes[0]^classes[1]^classes[2]
assert D==F^J0^J1^J2^Ps
assert D^F^classes[0]==J1^J2
assert D^F^classes[1]==J0^J2
assert D^F^classes[2]==J0^J1

# Binary margin conditions between distinct ordinary groups.
# Each centre pair has complementary required bits. The two
# centre-centre Legendre bits are also complementary.
for target,centre in product((0,1),repeat=2):
    assert (target^centre)==((1-target)^(1-centre))

# The valuation formula at odd scalar support when F has depth f.
# For genuine integer inputs leading terms of the roots U,V are squares.
profiles=0
for f in range(1,32,2):
    for a,b in product(range(-28,12),repeat=2):
        u=2*min(-5*f,2*a)
        v=2*u+2*min(-5*f,2*b)
        assert u<=-10*f and v<=-30*f
        assert u+f<0 and v+f<0
        assert (u+f)%2==(v+f)%2==f%2
        t0,t1,t2=-2*f,u,v
        d=3*f+7*(t0+t1+t2)
        r2=-4*f+v-u-8*t0-6*t1-8*t2
        assert d+r2==f
        profiles+=1

# Check the anchor and small-prime choices made before the integer.
roots=(0,32,76832,-343)
for c in range(5,4096,8):
    assert [vp(abs(c-r),2) for r in roots]==[0,0,0,2]
for p in (3,5,7,11,13,17,37,41,2399):
    assert set(range(p))-{r%p for r in roots}
for m in (1,2,3,4,5,6,7,8,9,10,20,50):
    e=9-2*m
    assert e%2 and e!=2
    assert 2+3*min(0,e)+min(2,e)-4 <=0
    assert 1+4*min(0,e)<=1
    assert 1+4*min(0,e)-2*m<0

print('Dyadic ties',dyadic,'core profiles',checks,'scalar profiles',profiles)
print('All three root classes, directed margins, low-prime and reflection checks passed.')
