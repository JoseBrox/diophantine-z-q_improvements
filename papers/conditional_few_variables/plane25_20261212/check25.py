#!/usr/bin/env python3
"""Replay the three illustrative 25-coordinate expansions and local checks.

Requires Python and SymPy. The fixtures do not certify defining constants.
The adjusted lifts deliberately use a negative pole parameter.
"""
from functools import reduce
from itertools import product
from math import gcd,lcm,prod
from hashlib import sha256
from random import Random
import json
from sympy import QQ, ZZ, Rational, symbols, cancel, Matrix, expand, sqrt
from sympy.polys.rings import ring

NAMES = ("X Br0 Br1 Vr0 Vr1 ell0 ell1 p0 p1 r0 r1 g0 g1 "
         "zc tc a Rstar B0 B1 L Up Vp Wp pp qp")
COORDS = symbols(NAMES)
X = COORDS[0]
zc,tc,a,Rstar,B0,B1,L,Up,Vp,Wp,pp,qp = COORDS[13:]
FIXTURES = ((1,1,1,13,29),(2,3,5,17,197),(3,2,7,23,421))
LINES = ((0,1,2),(2,3,5),(3,13,19))


class Pair:
    """Q(sqrt(2)) arithmetic as in verify_affine.py."""
    def __init__(self,x,y=0):
        self.x,self.y=x,y

    def parts(self):
        return self.x,self.y

    def __add__(self,v):
        v=pair(v)
        return Pair(self.x+v.x,self.y+v.y)

    __radd__=__add__

    def __neg__(self):
        return Pair(-self.x,-self.y)

    def __sub__(self,v):
        return self+(-v)

    def __rsub__(self,v):
        return -self+v

    def __mul__(self,v):
        v=pair(v)
        x,y=self.parts()
        t,u=v.parts()
        return Pair(x*t+2*y*u,x*u+t*y)

    __rmul__=__mul__

    def trace(self):
        return 2*self.x

    def norm(self):
        return self.x*self.x-2*self.y*self.y

    def inv(self):
        n=self.norm()
        assert n!=0
        return Pair(Rational(self.x,n),Rational(-self.y,n))

    def __truediv__(self,v):
        return self*pair(v).inv()

    def __rtruediv__(self,v):
        return self.inv()*v

    def __eq__(self,v):
        return self.parts()==pair(v).parts()


def pair(v):
    return v if isinstance(v,Pair) else Pair(v)


rho=Pair(0,1)
a0,b0,D=Pair(24,-16),Pair(-2,Rational(7,2)),Pair(-44,24)
d0=3-rho
delta=a0-b0*b0
R1=(a0,a0*b0)
assert a0*delta==D==-4*d0*d0


def P_Q(x,y):
    return tuple(prod(x-i*y-t[j] for i,*t in LINES) for j in (0,1))


def tests(Br,Vr,ell,ps,r):
    W=Vr-b0
    Y=Vr.trace()
    Z=(Vr+Br).trace()-1
    J=(rho*(W-4*Br+ps)).trace()
    C0=((1+rho)*(ell-W)).trace()
    C1=(rho*(ell-W)+(2-rho)*(ps-Br)).trace()
    xi=(2-rho)*(b0-r)
    return Y,Z,J,C0,C1,(C1-xi).norm()


def rows(lam,gamma,biglam,bsum,qline):
    Br,Vr,ell,ps,r,g=(Pair(*COORDS[j:j+2]) for j in range(1,13,2))
    As=r*r+g*X
    raw=[]
    for field in (a0*Vr+Br*Br*Vr-Br*Vr*(Vr-2*b0)+delta*Br,
                  ps*ell*ell-(ps*ps+As)*(ell+r)-ps*As,g*As-D*X**3):
        raw.extend(field.parts())
    N=tc-lam*zc
    G=1+gamma*N
    F=bsum+biglam*(r*r/(4*d0)).trace()
    P,Q=P_Q(zc,tc)
    Y,Z,J,C0,C1,norm=tests(Br,Vr,ell,ps,r)
    b=a+1
    cp=Rational(7,qline)
    raw.extend((G*F-N,a*(Q-P)-P,a*Rstar*Y-a-b*Z**2,
                a*b*B0-b*Rstar**2-a*C0**2,b*B1-b*norm-a*(J**2+Rstar**2),
                a*b*L-b*B0**2-a*B1**2,b*(Vp*Wp-a**2)+cp*a*L**2,
                b*(Up**2-Vp**2)-cp*a*pp**2,b*(Up**2-Wp**2)-cp*a*qp**2))
    return raw


def compiler(params):
    source,target=ring(COORDS,QQ)[0],ring(COORDS,ZZ)[0]
    polys=[]
    for row in rows(*params):
        expr=source.from_expr(row)
        den=lcm(*(c.denominator for c in expr.values()))
        polys.append(target.from_dict({k:int(c*den) for k,c in expr.items()}))
    assert len(polys)==15 and max(max(map(sum,row)) for row in polys)==3
    sq=sum((p*p for p in polys),target.zero)
    independent={}
    for p in polys:
        terms=list(p.items())
        for i,(e1,x) in enumerate(terms):
            for j,(e2,y) in enumerate(terms[:i+1]):
                k=tuple(x+y for x,y in zip(e1,e2))
                independent[k]=independent.get(k,0)+(1 if i==j else 2)*x*y
    assert dict(sq)=={k:x for k,x in independent.items() if x}
    assert max(map(sum,sq))==6 and len(COORDS)==25
    assert len({i for e in sq for i,x in enumerate(e) if x})==25
    assert sq[(0,)*5+(2,0,4)+(0,)*17]==reduce(gcd,sq.values(),0)==1
    return polys,sq


def modular(poly,vals,modulus):
    total=0
    for exps,coeff in poly.items():
        term=int(coeff)
        for x,e in zip(vals,exps):
            if e:term*=pow(x,e,modulus)
        total+=term
    return total%modulus


def plus(U,V):
    if U is None:return V
    if V is None:return U
    x,y=U
    z,w=V
    if x==z and y==-w:return None
    d=(3*x*x-D)/(2*y) if U==V else (y-w)/(x-z)
    out=d*d-x-z
    return out,d*(x-out)-y


def multiple(n):
    P=None
    for _ in range(abs(n)):P=plus(P,R1)
    if n<0:P=P[0],-P[1]
    return P


def slope(P):
    x,y=P
    assert y*y==x*(x*x-D)
    return y/x


def reference(n):
    x,y=multiple(n)
    W=(y+R1[1])/(x-a0) if x!=a0 else (3*x*x-D)/(2*y)
    Vr=W+b0
    Br=x/Vr
    assert a0*Vr+Br*Br*Vr-Br*Vr*(Vr-2*b0)+delta*Br==0
    assert W==slope((x,y))+a0/Br
    return Br,Vr


def omitted():
    def mod(x):
        x=Rational(x)
        return int(x.p)*pow(int(x.q),-1,11)%11
    def red(v):
        return tuple(mod(x) for x in v.parts())
    assert all(red(v)==(0,0) for v in multiple(5))
    assert red(a0)==(2,6)
    assert red(multiple(2)[0])==(1,9)
    z=-1/slope(multiple(10))
    assert red(z/11)==(8,3) and mod((11/z).trace())==8
    residues={}
    for n in (2,3,4,5,7,8,9):
        Br,Vr=reference(n)
        residues[n]=mod((Br+Vr).trace())
    assert residues=={2:5,3:2,4:0,5:0,7:3,8:0,9:8}
    Br,Vr=reference(2)
    assert Br==Vr==Pair(Rational(87,41),Rational(-129,164))
    return residues


def flags():
    Dirs=[(1,1),(1,0),(0,1)]
    s=sqrt(2)
    x,y,z,t=symbols('x y z t')
    bad=[]
    for i,j,k,h in product(range(3),repeat=4):
        V1,Ba=[x*p for p in Dirs[i]]
        V2,Bb=[y*p for p in Dirs[j]]
        L1,Pa=[z*p for p in Dirs[k]]
        L2,Pb=[t*p for p in Dirs[h]]
        eqs=[V1+V2+Ba+Bb,Pa-4*Ba+V1-Pb+4*Bb-V2,
             (1+s)*(L1-V1)+(1-s)*(L2-V2),
             s*(L1-L2-V1+V2)+(2-s)*(Pa-Ba)+(2+s)*(Pb-Bb)]
        M=Matrix([[r.expand().coeff(v) for v in (x,y,z,t)] for r in map(ZZ_to_expr,eqs)])
        if expand(M.det(method="berkowitz"))==0:
            bad.append((i,j,k,h))
            ns=M.nullspace()
            assert len(ns)==1 and all(v!=0 for v in ns[0])
            if i<2:assert ns[0][0]==ns[0][2] and ns[0][1]==ns[0][3]
    assert bad==[(0,1,0,1),(1,0,1,0),(2,2,2,2)]
    return bad


def ZZ_to_expr(v):
    return v+Rational(0)


def local():
    gate=reference_count=norm_count=signed=0
    for va,vb in ((1,0),(0,1)):
        for rr,c0,d1 in product(range(-15,16),repeat=3):
            assert (vb+2*rr-va-2*c0)%2
            d0=min(vb+2*rr,va+2*c0)-1
            ll=min(vb+2*d0,va+2*d1)-1
            if va-vb+2*ll>2*va:
                assert min(rr,c0,d0,d1,ll)>=1
            if min(rr,c0,d1)>=1:
                assert d0>=1 and ll>=1
            gate+=1
        for c1,j in product(range(-12,13),repeat=2):
            for vnorm in ([2*c1] if c1<0 else [0,1,2,3,10**3]):
                i0,i1=vb+vnorm,va+2*j
                if min(i0,i1)>=1+vb or i0==i1:
                    assert c1>=0 and j>=vb
                if vnorm>=1 and j>=vb:
                    assert min(i0,i1)>=1+vb
                norm_count+=1
        for w,zz in product(range(-50,51),repeat=2):
            assert (va-vb-2*zz)%2
            rr=min(va,vb+2*zz)-va-w
            if rr>=1:assert w<=-1 and zz>=1+w
            if w<=-1 and zz>=va:assert rr==-w
            reference_count+=1
    for n in range(51):
        for d in range(1,21):
            for other in range(-n,n+1):
                for which,sign in product((0,1),(-1,1)):
                    sigma=sign*other
                    U,V=sign*(n+d),other
                    if which:U,V=V,U
                    h=n-sigma+U-V
                    ps=n-sigma-U+V
                    assert h+ps==2*(n-sigma)
                    if which==(sign==-1):assert h>=d and ps==-d
                    else:assert ps>=d and h==-d
                    signed+=1
    return dict(gate=gate,shifted_norm=norm_count,reference=reference_count,signed=signed)


def orientations():
    count=0
    for p in (5,7,17,41):
        def vp(x):
            if x==0:return 1000
            c=0
            while x%p==0:x//=p;c+=1
            return c
        for x,y,i,j in product(range(1,p),range(1,p),range(1,5),range(1,5)):
            d=max(i,j)
            A,B=x*p**(d-i),y*p**(d-j)
            if (2*A-B)%p==0:A,B=B,A;i,j=j,i
            M=p**(2*d+1)
            for s in (0,3,-x+y):
                k=2*A*pow(2*A-B,-1,p)%p
                for m in range(1,2*d+1):
                    f=2*A*(k-1)-B*k-p**d*s*k*(k-1)
                    der=2*A-B-p**d*s*(2*k-1)
                    k=(k-f*pow(der,-1,p**(m+1)))%p**(m+1)
                assert vp(k)==d-i and vp(k-1)==d-j
                assert (2*A*(k-1)-B*k-p**d*s*k*(k-1))%M==0
                count+=1
    return count


def soluble(params):
    lam,gamma,biglam,_,_=params
    x,y=41+lam,22+gamma
    P,Q=P_Q(x,y)
    assert P*Q*(Q-P)!=0
    aa=Rational(P,Q-P);bb=aa+1
    N=y-lam*x
    f=Rational(N,1+gamma*N)
    cp=-Rational(Q,P)
    assert cp*aa/bb==-1
    Br,Vr=reference(2)
    count=0
    for n,ps0 in [(0,Pair(1)),(0,Pair(-3)),(0,Pair(4)/7),(0,a0),
                  (-2,None),(-1,None),(1,None),(2,None)]:
        if n==0:
            r=Pair(1);g=Pair(0);ps=ps0;ell=ps+1+1/ps
        else:
            U,V=multiple(2*n),multiple(n)
            s,t=n*slope(U),n*slope(V)
            h=(s+t)*V[0]/(U[0]-V[0])
            ps=h+s+t; ell=s+h
            r=n*slope(V);g=D*n/V[0]
        bsum=f-biglam*(r*r/(4*d0)).trace()
        raw=rows(lam,gamma,biglam,bsum,Rational(7,cp))
        Y,Z,J,C0,C1,norm=tests(Br,Vr,ell,ps,r)
        rr=(aa+bb*Z**2)/(aa*Y)
        b0p=(bb*rr**2+aa*C0**2)/(aa*bb)
        b1p=norm+aa*(J**2+rr**2)/bb
        Lp=(bb*b0p**2+aa*b1p**2)/(aa*bb)
        out=aa**2-cp*aa*Lp**2/bb
        fields=Br,Vr,ell,ps,r,g
        vals=[n,*(v for expr in fields for v in expr.parts()),x,y,aa,rr,b0p,b1p,Lp,0,1,out,1,out]
        subst=dict(zip(COORDS,map(Rational,vals),strict=True))
        assert all(row.xreplace(subst)==0 for row in raw)
        count+=1
    return count


def pole():
    s0,t0,cp=symbols("s0 t0 cp")
    coeff=cp*a/(1+a)
    e=coeff*L**2/a**2
    P,Q=s0**2/e,t0**2/e
    v,w=(1-P)/(1+P),(1-Q)/(1+Q)
    p,q=2*s0*a/(coeff*L*(1+P)),2*t0*a/(coeff*L*(1+Q))
    U2=a**2*(1-e)*(1+P)*(1+Q)/((1-P)*(1-Q))
    assert cancel(U2*v*w-(a**2-coeff*L**2))==0
    assert cancel(1-v**2-coeff*p**2)==cancel(1-w**2-coeff*q**2)==0


if __name__=="__main__":
    print(json.dumps(dict(mod11=omitted(),singular_directions=flags(),hensel=orientations())))
    print(json.dumps(local()))
    pole()
    for params in FIXTURES:
        polys,sq=compiler(params)
        rng=Random(params[-1])
        for p in (2,3,7,params[-1],1009):
            for _ in range(5):
                vals=[rng.randrange(p) for _ in COORDS]
                assert modular(sq,vals,p)==sum(modular(t,vals,p)**2 for t in polys)%p
        canonical=json.dumps(sorted((e,int(c)) for e,c in sq.items()),separators=(',',':'))
        print(json.dumps(dict(params=params,variables=len(COORDS),rows=len(polys),
                              degree=6,content=1,terms=len(sq),
                              digest=sha256(canonical.encode()).hexdigest(),
                              modular=25,adjusted_lifts=soluble(params))))
