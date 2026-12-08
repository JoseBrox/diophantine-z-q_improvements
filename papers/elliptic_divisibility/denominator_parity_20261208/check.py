"""Independent exact arithmetic checks for the parity gates, not a global proof."""
from fractions import Fraction as Q
from math import gcd, isqrt, prod
from itertools import combinations
import sympy as sp

P = [2,3,5,7,11,101,193,211]
Kset = [1,3,35,1055]
count = {}
def ck(name, b):
    assert b, name
    count[name] = count.get(name, 0) + 1

def v(x,p):
    x=Q(x)
    assert x
    def vp(n):
        n=abs(n); k=0
        while n%p==0: n//=p; k+=1
        return k
    return vp(x.numerator)-vp(x.denominator)

def t5(x): return x*(x*x-1)*(x*x-4)
def t7(x): return t5(x)*(x*x-9)
def rmenu(K): return next(r for r in [1,3,5,7] if K*r%8==7)
def vals(x,m):
    J=x**4+x*x+1; W=1+2*x*x
    C=W+prod(x-h for h in range(4))
    G=prod(x-h for h in range(466))
    F=G*prod(x-h for h in range(466,m))
    return J,J+8,W,C,1+G*G,F

# The 40 additional resultant nonvanishing certificates and the old ten.
x=sp.symbols('x'); J=x**4+x*x+1; W=1+2*x*x
C=W+prod(x-h for h in range(4)); p=101
small=[sp.Poly(f,x,modulus=p) for f in [J,J+8,W,C]]
def tau_rem(f):
    g=sp.Poly(1,x,modulus=p)
    for h in range(466): g=(g*sp.Poly(x-h,x,modulus=p)).rem(f)
    return g*g+1
for f,g in combinations(small,2): ck('old resultant certificates',f.gcd(g).degree()==0)
for f in small: ck('old resultant certificates',f.gcd(tau_rem(f)).degree()==0)
for sig in [-1,1]:
    for r in [1,3,5,7]:
        f=sp.Poly(sig*t5(x)+r,x,modulus=p)
        for g in small+[tau_rem(f)]: ck('new resultant certificates',f.gcd(g).degree()==0)

# Integer witness normalization, including F_m exceptional roots separately.
for m in [466,468,480]:
    for n in list(range(-18,0))+list(range(m,m+19)):
        J,J8,W,C,tau,F=vals(n,m)
        ck('integer factor properties',F>0 and all(z>0 and z%2 for z in [J,J8,W,C,tau]))
        sig=1 if t5(n)>=0 else -1
        for K in Kset:
            for b2 in [0,1]:
                i=(3-b2+v(F,2))%2
                q=2**(3-b2+i)*K*J*J8*W**(1-i)*C*tau*F
                r=next(r for r in [1,3,5,7] if (q//2**v(q,2))*(sig*t5(n)+r)%8==7)
                R=q*(sig*t5(n)+r)
                ck('unrestricted integer preparations',R>0 and v(R,2)>=2 and v(R,2)%2==0 and R//2**v(R,2)%8==7)
for n in range(-100,101):
    ck('integer fixed divisors',t5(n)%8==0 and t7(n)%16==0)

# All menu choices at a pole: exact factor valuations (not just leading-degree arithmetic).
for p in P:
    for l in range(1,5):
        for a in [-2,-1,1,2]:
            if a%p==0: continue
            x=Q(a,p**l)
            for m in [466,468]:
                J,J8,W,C,tau,F=vals(x,m)
                base=v(J,p)+v(J8,p)+v(C,p)+v(tau,p)+v(F,p)
                for sig in [-1,1]:
                    for r in [1,3,5,7]:
                        z=v(sig*t5(x)+r,p)
                        for K in Kset:
                            for b2 in [0,1]:
                                for i in [0,1]:
                                    mu=v(2**(3-b2+i)*K,p)+base+(1-i)*v(W,p)+z
                                    h=(b2 if p==2 else int(K%p==0)); deg=951+m-2*i
                                    expected=(4-b2 if p==2 else h)-deg*l
                                    ck('unrestricted exact pole profiles',mu==expected and (mu%2==1)==(l%2!=h) and mu<-(12 if p==2 else 0))

# Independently substitute the actual two quartic rows, both signs and dyadic choices.
A=2401; B=2268945*2**20; D=B*B
for a in range(-25,26):
    for b in range(1,18):
        if gcd(a,b)!=1: continue
        x=Q(a,b); s=x*x; Y2=(A+B*s)**2
        for sig in [-1,1]:
            Z=sig*x*(s-9)
            ck('quartic signed cubic row',D*Z*Z-s*Y2+(A*A-81*D)*s+(2*A*B+18*D)*s*s==0)
            for K in Kset:
                for b2 in [0,1]:
                    scale=K*(8 if b2 else 4); r=rmenu(K)*(2 if b2 else 1)
                    R=scale*(Z*(s-1)*(s-4)+r)
                    ck('quartic scalar row',D*R-scale*Z*Y2+scale*(2*A*B+5*D)*Z*s+scale*(A*A-4*D)*Z-scale*D*r==0 and R!=0)
for p in P:
    for l in range(1,11):
        for sig in [-1,1]:
            x=Q(sig,p**l)
            for K in Kset:
                for b2 in [0,1]:
                    R=K*(8 if b2 else 4)*(t7(x)+rmenu(K)*(2 if b2 else 1))
                    h=(b2 if p==2 else int(K%p==0)); mu=v(R,p)
                    ck('quartic exact pole profiles',mu==(2+b2 if p==2 else h)-7*l and mu<0 and (mu%2==1)==(l%2!=h))
                    if mu%2:
                        for mdepth in range(-8,9):
                            M=Q(p)**mdepth; K0=M*M/R; b0=R*(1-K0)**2
                            ck('quartic negative odd pole preserved',b0!=0 and v(b0,p)<=mu and v(b0,p)%2==1)
                        ck('quartic zero M boundary',v(R,p)==mu)

# Exact preparation of R/(T^2) at actual integer arguments.
def odd_depth_part(n):
    res=[]; q=3
    while n%2==0: n//=2
    while q*q<=n:
        e=0
        while n%q==0: n//=q; e+=1
        if e%2: res.append((q,e))
        q+=2
    if n>1: res.append((n,1))
    return res
for n in range(-12,13):
    for K in Kset:
        for b2 in [0,1]:
            R=K*(8 if b2 else 4)*(abs(t7(n))+rmenu(K)*(2 if b2 else 1))
            depth=4 if b2 else 2
            ck('quartic integer dyadic class',R>0 and v(R,2)==depth and R//2**depth%8==7)
            primes=odd_depth_part(R)
            P0=prod(p**(e//2+1) for p,e in primes)
            L=(8 if b2 else 4)*P0; a0=0 if b2 else 2*P0
            denom=4*L+1; root=isqrt(R*denom*denom)
            m=root-(root-a0)%L
            M=Q(m,denom); k=M*M/R; b0=R*(1-k)**2
            ck('quartic exact finite-real preparations',0<b0<1 and all(v(b0,p)>=0 for p,_ in primes) and v(b0,2)==4 and (b0*Q(1,16)).numerator*pow((b0*Q(1,16)).denominator,-1,8)%8==7 and isqrt(b0.denominator)**2==b0.denominator)

# Direct-native valuation obstruction, including positive odd charges, using actual rational factors.
for p in [2,3,7,101]:
    for mu in [-17,-3,1,3,17]:
        R=Q(p)**mu
        for D0 in [1,2]:
            t=4*D0+15
            for u0 in [*range(-4,9),20,40,80,160,320,640]:
                for w0 in [*range(-4,9),20,40,80,160,320,640]:
                    u=Q(p)**u0; w=Q(p)**w0
                    L1=1-R**(-t)*u*u; L2=1-R**(-t)*w*w; L3=1-R*(w/u)**2
                    Bstar=2**12*R*(L1*L2*L3)**2
                    vv=v(Bstar,p); delta=12 if p==2 else 0
                    ck('native three-factor valuations',vv==delta+mu+2*(min(0,2*u0-t*mu)+min(0,2*w0-t*mu)+min(0,mu+2*(w0-u0))) and vv%2==1)
                    if p!=2 and mu>0 and vv>0:
                        ck('native positive charge',u0>2*D0*mu and w0>2*D0*mu)
print(count, 'TOTAL', sum(count.values()))
