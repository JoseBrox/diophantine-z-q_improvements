"""Exact arithmetic certificate for affine_packet_descent.md (Python 3)."""
from itertools import combinations
from math import gcd, isqrt, prod

# Pocklington: factors shown divide n-1, their product exceeds sqrt(n),
# and base 2 witnesses the full indicated power of each prime factor.
CERT = {
    654626168773: (102523, 197),
    1893178880091517: (654626168773,),
    17846135088240646315903: (3534899177, 22574677),
    76544106046897323824869827175082491228394030631113:
        (17846135088240646315903, 1893178880091517),
    18086409457: (376800197,),
    72345637829: (18086409457,),
    8094793568820667: (72408263, 5059),
    5467671517754716353185292534667273:
        (8094793568820667, 72345637829),
    76544106090489708802243592835553348322678470483369:
        (5467671517754716353185292534667273,),
}

def prime(n):
    if n < 2:
        return False
    if n < 10**10:
        return all(n % d for d in range(2, isqrt(n) + 1))
    fs = CERT[n]
    F = prod(fs)
    return ((n - 1) % F == 0 and F * F > n
            and pow(2, n - 1, n) == 1
            and all(prime(q) and gcd(pow(2, (n - 1)//q, n) - 1, n) == 1
                    for q in fs))

def legendre(a, p):
    s = pow(a % p, (p - 1)//2, p)
    assert s in (1, p - 1)
    return 1 if s == 1 else -1

def prime_factors(n):
    for p in range(2, isqrt(n) + 1):
        if p*p > n:
            break
        if n % p == 0:
            yield p
            while n % p == 0:
                n //= p
    if n > 1:
        yield n

def add(P, Q, D, p):
    if P is None:
        return Q
    if Q is None:
        return P
    x, y = P
    u, v = Q
    if x == u and (y+v) % p == 0:
        return None
    if x == u:
        l = (3*x*x-D) * pow(2*y % p, -1, p) % p
    else:
        l = (v-y) * pow((u-x) % p, -1, p) % p
    z = (l*l-x-u) % p
    return z, (l*(x-z)-y) % p

def mul(P, n, D, p):
    R = None
    while n:
        if n % 2:
            R = add(R, P, D, p)
        P = add(P, P, D, p)
        n //= 2
    return R

# q, a, b, lesser sqrt(2), order at it, order at conjugate
COLORS = [
    (144497, 281, -256, 9669, 173, 7253),
    (1600721, -55, -1264, 614466, 25013, 400153),
    (1876241, -1175, -704, 503429, 468473, 29353),
    (4839761, 2185, -256, 885349, 75553, 1211033),
    (7793873, 2633, -928, 3843655, 121697, 389957),
    (11888369, -1063, -3280, 2072910, 2971561, 185789),
]
qs = [r[0] for r in COLORS]
orders = []
for p, a, b, r, h0, h1 in COLORS:
    assert prime(p) and p == a*a+b*b
    assert (a%16,b%16,a%7,b%7) == (9,0,1,3)
    assert 0 < 2*r < p and r*r%p == 2
    for rho,h in ((r,h0),(p-r,h1)):
        D=(3-rho)**2 % p
        x,y=(1+rho)%p,2*rho%p
        assert (y*y-(x*x*x-D*x))%p == 0
        assert h%2 and mul((x,y),h,D,p) is None
        assert all(mul((x,y),h//ell,D,p) is not None
                   for ell in prime_factors(h))
        orders.append(h)
assert all(gcd(a,b)==1 for a,b in combinations(orders,2))
assert all(gcd(a,prod(qs+[2,3,5,7,11,193,431]))==1 for a in orders)
assert all(legendre(a,b)==1 for a,b in combinations(qs,2))
assert all(legendre(7,p)==-1 for p in qs)
assert not any((a+b)%2==0 and (a+b)//2 in qs for a,b in combinations(qs,2))

j=1362262030542930176889714284196388745383
B=8748948855073592000015829
V=36908834044750691295
assert j==7*prod(qs) and j%8==7 and B%2==1 and gcd(B,j)==1
assert B*B>16*j and 2*B+j-V*V==16
data=[
 (76544106046897323824869827175082491228394030631113, B, 4,
  19136026511724330956217454606533409038700507653821,
  59862245656196248458235168072860846379654562283949,
  45117545223050490974723023049258565152939574190762),
 (76544106090489708802243592835553348322678470483369, B+j, V,
  54533022931959059044748396899311942989935279586778,
  25951995324582248667425243043637465090035472863198,
  33660973190996190771990922580625546399044497236083),
]
for (p,U,T,z,w,res),sign in zip(data,(-1,1)):
    assert prime(p) and p==B*B+sign*16*j and p%8==1
    assert U*U-j*T*T==p and gcd(U*T*j,p)==1
    assert all(legendre(p,q)==legendre(q,p)==1 for q in [7]+qs)
    assert z*z%p==j%p and w*w%p==(2*j)%p
    assert ((w-z)*(U*z-j*T))%p==res
    assert legendre(U,p)==legendre(res,p)==-1
print("Verified six selected-prime arithmetic conditions and both Cassels obstructions.")
