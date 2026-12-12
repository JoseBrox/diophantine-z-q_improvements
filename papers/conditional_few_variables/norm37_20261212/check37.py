#!/usr/bin/env python3
"""Finite calculations for README.md, Python 3.12/SymPy 1.14.

The source, field and test utilities adapt the team's smooth check38.py.
All fixtures illustrate the equations. No defining member is certified.
"""
import json
from hashlib import sha256
from itertools import permutations, product
from fractions import Fraction as Fr
from functools import reduce
from math import gcd, isqrt, lcm, prod
from random import Random

from sympy import Matrix, QQ, ZZ, Rational, discriminant, symbols
from sympy.polys.rings import ring

QLOCK = (29,197,421)
QQQ = prod(QLOCK)
GAMMA = 1+29*197*pow(29*197,-1,421)
FIXTURES = tuple((10+j*QQQ,GAMMA+(2-j)*QQQ,y,50+j,p,k,L)
                 for j,(y,p,k,L) in enumerate(((0,2,11,13),(5,3,13,17),(6,5,17,19))))
NAMES = ("X X2 x00 x01 x10 x11 W0 W1 s0 s1 t0 t1 h0 h1 ws0 ws1 a0c a1c z0 z1 "
         "zc Tc Qc u Rg Pg Ug Vg Gg Yg Pp Qp pp qp Kp Up Vp")
COORDS = symbols(NAMES)
X, X2 = COORDS[:2]
zc, Tc, Qc, u, Rg, Pg, Ug, Vg, Gg, Yg = COORDS[20:30]
Pp, Qp, pp, qp, Kp, Up, Vp = COORDS[30:]
GRID = (1,2,4,3)


class Pair:
    def __init__(self,x,y=0):
        self.x, self.y = x,y

    def parts(self):
        return self.x,self.y

    def __add__(self,other):
        other = pair(other)
        return Pair(self.x+other.x,self.y+other.y)

    __radd__=__add__

    def __neg__(self):
        return Pair(-self.x,-self.y)

    def __sub__(self,other):
        return self+(-pair(other))

    def __rsub__(self,other):
        return pair(other)-self

    def __mul__(self,other):
        a,b = self.parts()
        c,d = pair(other).parts()
        return Pair(a*c+2*b*d,a*d+b*c)

    __rmul__=__mul__

    def trace(self):
        return 2*self.x

    def norm(self):
        return self.x*self.x-2*self.y*self.y

    def conj(self):
        return Pair(self.x,-self.y)

    def inv(self):
        return Pair(Rational(self.x,self.norm()),Rational(-self.y,self.norm()))

    def __truediv__(self,other):
        return self*pair(other).inv()

    def __rtruediv__(self,other):
        return self.inv()*other

    def __eq__(self,other):
        return self.parts()==pair(other).parts()


def pair(x):
    return x if isinstance(x,Pair) else Pair(x)


d0=Pair(3,-1)
D=-4*d0*d0
weight=1/(4*d0)
xR,yR=Pair(1,1),Pair(0,2)
a0=xR-d0*d0/xR
b0=yR*(1+d0*d0/(xR*xR))/a0
delta=a0-b0*b0
R1=(a0,a0*b0)
assert a0*delta==D and a0.norm()==64
assert weight==Pair(Rational(3,28),Rational(1,28))
theta=xR
assert a0==Pair(24,-16)
assert theta.norm()==-1
assert 2*(1+1/theta)*Pair(0,Rational(1,4))==1


def contact_basis(r,g,y1):
    # Ordered monomials 1,y,x,xy.
    G=(5,(g*r-1),g*(5-r)-1,-g)
    G=(G[0]-g*r*(5-r),*G[1:])
    N=(r*y1,-r,-y1,1)
    mat=Matrix([G,N])
    for m in Matrix.eye(4).tolist():
        trial=mat.col_join(Matrix([m]))
        if trial.rank()>mat.rows:
            mat=trial
    assert mat.rows==4 and mat.det()
    return mat


def gridval(x,y):
    return prod((x-j)*(y-j) for j in GRID)


def rows(fix,override_B=None):
    r,g,y1,B,p,k,Lambda=fix
    B0=B+Rational(1,QQQ) if override_B is None else override_B
    x0,x1,W,s,t,h,ws,a,z=(Pair(*COORDS[j:j+2]) for j in range(2,20,2))
    ps=s+h+t
    raw=[X2-X*X]
    for v in (x0+x1-W*W+a0,x0*x1-a0*(W+b0)*(W+b0),a-h*ps,
              D*(h+ps)*ws-(s-t)*h+t*t,z-ws*(s-t-D*ws),a*z-X2*X2):
        raw.extend(v.parts())
    F=B0+p**k+Lambda*(weight*(a-D*z)).trace()
    m00,m01,m10,m11=contact_basis(r,g,y1).inv()*Matrix([1,F,zc,Tc])
    l1,l2,l3,l4=(m11-i*(m10+m01)+i*i*m00 for i in GRID)
    L=5*m00-m10-m01
    Cstar=gridval(r,5-r)
    raw.extend((m00*m11-m10*m01,L*Qc-l1*l2,L*u-Cstar*Qc*(Qc+3*l4+l1)))
    C0,C1=(s+h-W).parts()
    J=(h-theta*ps).trace()
    E=u+(Pair(0,1)*(theta*theta*x0-x1)).trace()
    Delta=(theta*theta*x0-x1).trace()
    raw.extend((Rg*E-J**2-u*Delta,7*u*Pg-(L+u)**2,
                Ug*E-C1**2-Pg-J*W.trace(),Vg-C0**2-Pg*Ug,
                L*Gg+7*u*Yg-Rg**2,Pg*Gg+L*Yg-Vg**2))
    H=u**2-2*Rg*Vg+Gg*Yg
    raw.extend((pp**2-7*u*Pp,qp**2-7*u*Qp,Up*Vp-H,
                (L+Pp)*Up-(L+Qp)*Kp,(L-Pp)*Vp-(L-Qp)*Kp))
    return raw


def compiler(fix):
    source,target=ring(COORDS,QQ)[0],ring(COORDS,ZZ)[0]
    polys=[]
    for row in rows(fix):
        expr=source.from_expr(row)
        den=lcm(*(c.denominator for c in expr.values()))
        polys.append(target.from_dict({k:int(c*den) for k,c in expr.items()}))
    assert len(polys)==27 and all(max(map(sum,row))==2 for row in polys)
    sq=sum((p*p for p in polys),target.zero)
    independent={}
    for p in polys:
        terms=list(p.items())
        for i,(e1,a) in enumerate(terms):
            for j,(e2,b) in enumerate(terms[:i+1]):
                k=tuple(x+y for x,y in zip(e1,e2))
                independent[k]=independent.get(k,0)+(1 if i==j else 2)*a*b
    assert dict(sq)=={e:k for e,k in independent.items() if k}
    assert max(map(sum,sq))==4 and len(COORDS)==37
    assert len({i for e in sq for i,x in enumerate(e) if x})==37
    assert sq[(4,)+(0,)*36]==reduce(gcd,sq.values(),0)==1
    return polys,sq


def modular(poly,vals,modulus):
    total=0
    for exps,coeff in poly.items():
        term=int(coeff)
        for x,e in zip(vals,exps):
            if e:
                term*=pow(x,e,modulus)
        total+=term
    return total%modulus


def plus(U,V,Dc):
    if U is None:
        return V
    if V is None:
        return U
    x,y=U
    z,w=V
    if x==z and y==-w:
        return None
    d=(3*x*x-Dc)/(2*y) if U==V else (y-w)/(x-z)
    out=d*d-x-z
    return out,d*(x-out)-y


def multiple(n,base=R1,Dc=D):
    U=None
    for _ in range(abs(n)):
        U=plus(U,base,Dc)
    if n<0:
        U=U[0],-U[1]
    return U


def slope(P):
    x,y=P
    assert y*y==x*(x*x-D)
    return y/x


def reference():
    H,HminusR=multiple(2),R1
    x0,x1=H[0],HminusR[0]
    W=(H[1]+HminusR[1])/(x0-x1)
    assert x0+x1==W*W-a0 and x0*x1==a0*(W+b0)*(W+b0)
    assert W*x0-a0*(W+b0)==H[1] and W*x1-a0*(W+b0)==-HminusR[1]
    return x0,x1,W


def point(n,ps):
    if n==0:
        h=1/ps
        return ps+1,-h-1,h,Pair(0),Pair(1),Pair(0)
    U,V=multiple(2*n),multiple(n)
    s,t=n*slope(U),n*slope(V)
    f,g=n*n/U[0],n*n/V[0]
    h=(s+t)*f/(g-f)
    a,z=n*n*V[0],n*n/V[0]
    assert a-D*z==n*n*slope(V)*slope(V)
    assert a-D*z==4*n*n*multiple(2*n,(xR,yR),d0*d0)[0]
    return s,t,h,f/h,a,z


def lifts(fix):
    r,g,y1,B,p,k,Lambda=fix
    x,y=-3,-1
    G=(5-r-y)*(1+g*(x-r))-(x-r)
    assert G and (x-r)*(y-y1)
    _,F,zc0,Tc0=contact_basis(r,g,y1)*Matrix([1,y,x,x*y])/G
    assert _==1 and F==Rational((x-r)*(y-y1),G)
    Cstar=gridval(r,5-r)
    L=Rational(5-x-y,G)
    l1,l2,l3,l4=(Rational((x-j)*(y-j),G) for j in GRID)
    Q=l1*l2/L
    value=Cstar*Q*(Q+3*l4+l1)/L
    scale=7*value*L
    sqrtscale=Rational(isqrt(7*Cstar*gridval(x,y)),G*(5-x-y))
    assert sqrtscale**2==scale and value>0
    x0,x1,W=reference()
    D0,D1=(theta*theta*x0).trace(),x1.trace()
    count=0
    for n,ps0 in [(0,Pair(1)),(0,Pair(-3)),(0,Pair(4)/7),(0,a0),
                  (-2,None),(-1,None),(1,None),(2,None)]:
        s,t,h,ws,a,z=point(n,ps0)
        ps=s+t+h
        B0=F-p**k-Lambda*(weight*(a-D*z)).trace()
        raw=rows(fix,B0)
        C0,C1=(s+h-W).parts()
        J=(h-theta*ps).trace()
        E=value+(Pair(0,1)*(theta*theta*x0-x1)).trace()
        rr=(J**2+value*(D0-D1))/E
        pg=(L+value)**2/(7*value)
        ug=(C1*C1+pg+J*W.trace())/E
        vg=C0*C0+pg*ug
        det=L**2-7*value*pg
        gg=(L*rr**2-7*value*vg**2)/det
        yg=(L*vg**2-pg*rr**2)/det
        H=value**2-2*rr*vg+gg*yg
        assert H==(value-rr*vg/value)**2-scale*((yg+(L+value)*gg/(7*value))/value)**2
        fields=x0,x1,W,s,t,h,ws,a,z
        vals=[n,n*n,*(v for field in fields for v in field.parts()),
              zc0,Tc0,Q,value,rr,pg,ug,vg,gg,yg,
              L,L,sqrtscale,sqrtscale,1,1,H]
        subst=dict(zip(COORDS,map(Rational,vals),strict=True))
        assert all(row.xreplace(subst)==0 for row in raw)
        count+=1
    return count


def grid_checks():
    x,y,r,g=symbols('x y r g')
    regular=0
    for perm in permutations((1,2,3,4)):
        ker=Matrix([[xx,1,-xx*yy,-yy] for xx,yy in enumerate(perm,1)]).nullspace()
        if not ker:
            continue
        if perm==(4,3,2,1):
            continue
        q=QLOCK[regular]
        a,b,c,d=ker[0]*lcm(*(i.q for i in ker[0]))
        h=1+(regular==2)
        poly=((-5)*(1+h*(x-10))-(x-10))*(c*x+d)-(a*x+b)*(1+h*(x-10))
        Dq=int(discriminant(poly,x))
        assert Dq==(229,12984,49296)[regular]
        assert pow(Dq,(q-1)//2,q)==q-1 and pow(-14,(q-1)//2,q)==q-1
        assert GAMMA%q==h
        regular+=1
    assert regular==3
    L=5-x-y
    di=[(x-j)*(y-j) for j in GRID]
    assert (di[2]-di[0]-3*L).expand()==0
    assert (di[3]-di[1]-L).expand()==0
    assert (di[2]*di[3]-di[0]*di[1]-L*(3*di[3]+di[0])).expand()==0
    G=L+g*(x-r)*(5-r-y)
    assert (G.subs(y,5-x)-g*(x-r)**2).expand()==0
    assert (G.diff(x).subs(g,-L/((x-r)*(5-r-y)))/
            G.diff(y).subs(g,-L/((x-r)*(5-r-y)))-
            (5-r-y)**2/(x-r)**2).cancel()==0
    for fix in FIXTURES:
        rr,gg,y1,*_=fix
        M=contact_basis(rr,gg,y1)
        assert all(G.subs({x:xx,y:yy,r:rr,g:gg})!=0 for xx,yy in product(GRID,repeat=2))
        assert M.det() and y1 not in GRID and y1!=5-rr
    return regular


def numerical_margin():
    margins=[]
    for e in range(1,17):
        for d in range((e+1)//2,min(e,8)+1):
            for s in range(4*e+1):
                if s<=3:
                    if e!=d or e==1 or (e==2 and s!=2):
                        continue
                    good=d+s
                elif s==4:
                    good=4
                else:
                    good=s-d//2
                margins.append(Fr(d+good-4,d))
    assert min(margins)>=Fr(5,9)
    assert Fr(5,9)-5*Fr(1,1000)-Fr(1,1000)>Fr(53,100)
    assert Fr(101,200)+Fr(1,1000)<Fr(53,100)
    count=0
    for j in range(1,61):
        for b in range(61):
            for extra in range(61) if j==b else (0,):
                z=min(b,j)+extra
                r=max(0,z-b)
                assert 2*r+j>=z
                count+=1
    return dict(cases=len(margins),min_small=str(min(margins)),graph_orders=count)


def local():
    loss=gate=depth=0
    for j,v in product(range(1,101),range(-50,100)):
        dep=max(0,2*j-v)
        assert 2*j-dep<=1+max(v-1,0)
        if dep==0:
            assert max(v-1,0)>=1
        loss+=1
    # All local norm valuations. Infinity represents a zero coordinate.
    inf=float("inf")
    for r,s in product([*range(-40,41),inf],repeat=2):
        vG=min(2*r,1+2*s)-1
        vY=min(2*s,2*r-1)-1
        assert vG+vY==min(4*r-1,4*s+1)-2
        if r<2 or s<1:
            assert (vG+vY)%2==1 and vG+vY<min(2,r+s)
        else:
            assert min(vG+vY,r+s)>=3
        gate+=1
    # Comparisons. In the regular case J>0, E and Tr(W) integral.
    regular=comparison=0
    for b,e in product(range(-30,31),range(31)):
        vPU=min(2*b,-1)-e-1
        assert vPU<min(2*b,0)
        regular+=1
    for d,b in product(range(1,51),range(-100,101)):
        # In a polar reference v(E)=-2d and v(J Tr W)>=1-2d.
        vPU=min(2*b,-1,1-2*d)+2*d-1
        if b<=-d:
            assert 2*b<min(-1,1-2*d) and vPU<0 and vPU%2
        else:
            assert vPU>=0
        if b>=d and d>=2:
            assert min(2*b,-1,-d)+2*d-1>=1
        comparison+=1
    for n in range(51):
        for d in range(1,21):
            for other in range(-n,n+1):
                for which,sign in product(("U","V"),(-1,1)):
                    sigma=sign*other
                    a,b=sign*(n+d),other
                    if which=="V":
                        a,b=b,a
                    vh=n-sigma+a-b
                    vp=n-sigma-a+b
                    assert vh+vp==2*(n-sigma)>=0
                    if (which=="U")==(sign==1):
                        assert vh>=d and vp==-d
                    else:
                        assert vp>=d and vh==-d
                    assert n-abs(other)>=0 and n+d+1>=2
                    depth+=1
    return dict(loss=loss,gate=gate,regular=regular,comparison=comparison,signed_depths=depth)


def reference_checks():
    # Quotients in the two slots permit only opposite assignments.
    flags=0
    for A,B in product(range(4),repeat=2):
        def candidates(t):
            return Pair(1),t*t,-1/(t*t),Pair(-1)
        M=candidates(theta)[A]+candidates(theta.conj())[B]
        if A+B==3:
            assert M==0
        else:
            assert M!=0
            nm=abs(M.norm())
            for q in (2,3):
                while nm%q==0:
                    nm//=q
            assert nm==1
        flags+=1
    bounds=0
    for a,b in product((False,True),repeat=2):
        jsum=(-theta if a else Pair(1))+(-theta.conj() if b else Pair(1))
        assert abs(jsum.norm()) in (2,4)
        bounds+=1
    # Actual odd annihilator packet at the compatible Gaussian class.
    ell=176081
    assert (-55)**2+416**2==ell
    assert (-55)%16==9 and 416%16==0 and (-55)%7==1 and 416%7==3
    for root in (9633,166448):
        assert root**2%ell==2
        a1,b1=(1+root)%ell,(2*root)%ell
        dd=(3-root)**2%ell
        xr=(a1-dd*pow(a1,-1,ell))%ell
        yr=b1*(1+dd*pow(a1,-2,ell))%ell
        assert (yr**2-xr**3-4*dd*xr)%ell==0
        def add(P,Q):
            if P is None or Q is None:
                return Q if P is None else P
            x,y=P; z,w=Q
            if x==z and (y+w)%ell==0:
                return None
            if P==Q:
                m=(3*x*x+4*dd)*pow(2*y,-1,ell)
            else:
                m=(y-w)*pow(x-z,-1,ell)
            t=(m*m-x-z)%ell
            return t,(m*(x-t)-y)%ell
        def mul(P,n):
            ans=None
            while n:
                if n%2:
                    ans=add(ans,P)
                P=add(P,P)
                n//=2
            return ans
        assert any(mul((xr,yr),c) is None for c in (43993,2753))
    # Hensel relation, including unequal depths and both nonzero orientations.
    crt=0
    for ell,root in ((17,6),(41,17),(73,32),(89,25)):
        assert root**2%ell==2
        for e1,e2,c1,c2 in product(range(1,9),range(1,8),range(1,8),range(1,8)):
            d=max(e1,e2)
            modulo=ell**(2*d+1)
            rt=root
            for _ in range(6):
                rt=(rt-(rt*rt-2)*pow(2*rt,-1,modulo))%modulo
            assert rt*rt%modulo==2
            a1=ell**(d-e1)*c1
            a2=ell**(d-e2)*c2
            if ((1+rt)*a1+a2)%ell==0:
                rt=(-rt)%modulo
                a1,a2=a2,a1
            A=(1+rt)*a1
            assert (A+a2)%ell
            # Choose a mock pole residue and formal source offsets.
            # At d=1 the leading Lr is unchanged by the target shift.
            if d==1:
                j0=A*pow(A+a2,-1,ell)%ell
                W0=a1*pow(j0,-1,ell)%ell
                L0=(2+rt)*W0%ell
                P0=(c1+c2+1)%ell
                offset=((1+rt)*c1-c2)%ell
                target=(-P0*pow(L0,-1,ell)-offset)%ell
            else:
                target=0
            B=ell**d*target%modulo
            j=0
            for _ in range(6):
                value=a2*j+A*(j-1)+B*j*(j-1)
                deriv=a2+A+B*(2*j-1)
                j=(j-value*pow(deriv,-1,modulo))%modulo
            assert (a2*j+A*(j-1)+B*j*(j-1))%modulo==0
            assert gcd(j,modulo)==gcd(a1,modulo)
            assert gcd(j-1,modulo)==gcd(a2,modulo)
            if d==1:
                denom=(j*(j-1))%ell
                num=(-a2*j-A*(j-1))%modulo
                assert num%ell==0
                actual=(num//ell*pow(denom,-1,ell))%ell
                assert (P0+L0*(actual+offset))%ell==0
            crt+=1
    return dict(flags=flags,reference_orders=bounds,crt=crt)

def norm_identity():
    A,B,g,y=symbols('A B g y')
    S=B+u
    P=S**2/A
    R2=B*g+A*y
    V2=P*g+B*y
    assert (R2*V2-u**2*g*y-A*B*(y+S*g/A)**2).expand()==0
    assert (R2*V2-u**2*g*y-A*B*(y-S*g/A)**2).expand()!=0
    assert (S*R2+A*V2-(S+B)*(S*g+A*y)).expand()==0

if __name__=="__main__":
    norm_identity()
    print(json.dumps(dict(grid_avoidance=grid_checks(),**numerical_margin(),**local(),**reference_checks())))
    for fix in FIXTURES:
        polys,sq=compiler(fix)
        rng=Random(fix[0])
        for p in (2,3,7,fix[-1],1009):
            for _ in range(5):
                vals=[rng.randrange(p) for _ in COORDS]
                assert modular(sq,vals,p)==sum(modular(t,vals,p)**2 for t in polys)%p
        coeffs=sorted((tuple(e), int(c)) for e,c in sq.items())
        digest=sha256(json.dumps(coeffs, separators=(',',':')).encode('ascii')).hexdigest()
        print(json.dumps(dict(fixture=fix,digest=digest,variables=len(COORDS),rows=len(polys),
                              degree=4,content=1,terms=len(sq),
                              largest=int(max(map(abs,sq.values()))),
                              modular=25,adjusted_lifts=lifts(fix))))
