"""Finite checks for the symmetric chord and both selected contact types.

Run with python -B from this directory. The illustrative parameters verify
the algebra and the local lifting step only. They are not a defining
specialization and do not test the conditional height statements.
"""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from math import lcm
from pathlib import Path
from runpy import run_path
import sys
import sympy as sp
from sympy.ntheory.modular import solve_congruence

smooth=Path(__file__).resolve().parents[1]/'_support'
sys.path.insert(0,str(smooth))
import padic38 as z
from padic38 import Slot,Padic,power,root_of_two,coefficients,TARGET

old=run_path(str(smooth/'check-graph-sieve-20261212.py'))
Field,Curve=old['K'],old['E']
coords=sp.symbols('X X2 x00 x01 x10 x11 W0 W1 a0c a1c b0c b1c r0 r1 ell0 ell1 h0 h1 q0 q1 M Tc A P U R V G Y Pp Qp pp qp Kp Up Vp')
rho=sp.Symbol('rho')
lam=379
corr=lam**2003
c=2
def components(f):
    r=sp.rem(sp.Poly(f,rho),sp.Poly(rho*rho-2,rho))
    return r.nth(0),r.nth(1)
def trace(f):
    return 2*components(f)[0]
def contact(M,F):
    L,l1,l2=M-2*F-3,M-F-1,M+F-5
    return l1,l2,l1+2*L,l2+3*L,L+2*M,L

def equations():
    X,X2=coords[:2]
    x0,x1,W,a,b,r,ell,h,q=[x+rho*y for x,y in zip(coords[2:20:2],coords[3:20:2])]
    M,Tc,A,P,U,R,V,G,Y,Pp,Qp,pp,qp,Kp,Up,Vp=coords[20:]
    a0,b0,D=24-16*rho,-2+7*rho/2,-4*(3-rho)**2
    field=(x0+x1+a0-W*W,x0*x1-a0*(W+b0)**2,b-a*r,a*a-b*r-D*X2**2,
           h+q+a-ell*ell,h*q-a*(h+q+a)-2*b*ell-b*r)
    rows=[X2-X*X,*(v for t in field for v in components(t))]
    F=57*lam*trace((3+rho)*a/7)
    l1,l2,l3,l4,B,L=contact(M,F)
    Jc=2*l2+3*l1+6*L
    rows.extend((L*Tc-l1*l2,M*A-13*Tc*(Tc+Jc)))
    T=A+P
    mu,nu,xi,gamma=1-rho,1+4*rho,rho,1+3*rho
    J,K=trace(ell-W),trace(gamma*(ell-W))
    delta=nu**2*x0-mu**2*x1
    E,Delta=T+trace(gamma*delta),trace(delta)
    C=trace((3+rho)*(h-x0+7*(q-x1))/7+xi*(nu**2*x0+mu**2*x1))
    rows.extend((A*P-c**2*B**2,U*E-(J+T)**2-T*Delta,R-C*C-T*U+B**2/corr,
                 V-K*K-(1+U)*Delta-2*J-T,B*G+A*Y-R**2,P*G+B*Y-V**2,
                 pp**2-A*Pp,qp**2-A*Qp,Up*Vp-(1-c)**2*B**2+2*R*V-G*Y,
                 (B+Pp)*Up-(B+Qp)*Kp,(B-Pp)*Vp-(B-Qp)*Kp))
    return [sp.Poly(f,*coords,domain=sp.QQ) for f in rows]

def symbolic(rows):
    a,b,r,D,h,q,X,L,s,A,B,G,Y,z=sp.symbols('a b r D h q X L s A B G Y z')
    coeff=sp.Poly(z**3-D*X**4*z-(L*z-a*L-b)**2-(z-a)*(z-h)*(z-q),z)
    for t in coeff.all_coeffs():
        t=t.subs({b:a*r,D:(a*a-a*r*r)/X**4,q:L*L-a-h})
        rel=h*(L*L-a-h)-a*(L+r)**2
        assert sp.rem(t,rel,h)==0
    ell=1+s+1/s
    assert sp.cancel((ell+1)*(s+1/s)-ell**2+1)==0
    assert sp.cancel((B*G+A*Y)*(s*s*G/A+B*Y)-A*B*(Y+s*G/A)**2-(B-s)**2*G*Y)==0
    flags=[]
    ratios=[]
    for rr in (sp.sqrt(2),-sp.sqrt(2)):
        alpha=1/(3-rr)
        beta=7*alpha
        mu,nu=1-rr,1+4*rr
        flags.append((rr,rr-(alpha-beta)/nu**2,-rr-(alpha-beta)/mu**2,-rr))
        ratio=(1+rr)/nu
        ratios.append((ratio,ratio**3*alpha*(3+rr)/7))
    matching=[(i,j) for i,j in product(range(4),repeat=2) if sp.simplify(flags[0][i]-flags[1][j])==0]
    assert matching==[(0,3),(3,0)]
    assert all(sp.simplify((x*y)**2-1)!=0 for x,y in product(*ratios))
    assert len(coords)==36 and len(rows)==26 and all(row.total_degree()==2 for row in rows)
    out=Counter()
    for row in rows:
        terms=row.clear_denoms(convert=True)[1].terms()
        for (u,v),(x,y) in product(terms,repeat=2):
            out[tuple(i+j for i,j in zip(u,x))]+=int(v*y)
    support=sorted((e,hex(n)) for e,n in out.items() if n)
    assert out[(4,)+(0,)*35]==1
    assert {i for e,_ in support for i,m in enumerate(e) if m}==set(range(36))
    assert max(map(lambda s:sum(s[0]),support))==4
    digest=sha256(json.dumps(support,separators=(',',':')).encode()).hexdigest()
    return dict(vars=36,rows=26,degree=4,terms=len(support),digest_hex=digest,flags=matching)

def inert():
    k=Field(3)
    E=Curve(k,True)
    R=E.R
    assert R==((0,2),(2,2)) and E.mul(2,R)==E.T
    assert k.div(R[1],R[0])==(1,2)
    rational=Curve(Field(0),True)
    x,y=rational.mul(4,rational.R)
    w=k.co(*rational.k.scale(3,rational.k.div(y,x)))
    assert w==(2,2)
    for t in (w,k.div(R[1],R[0])):
        assert t[0]
    for x in (k.sq(w),R[0]):
        assert 2*k.div(x,E.d)[0]%3==2
        for sign in (-1,1):
            assert 2*sign*k.mul(k.sq(k.co(1,sign)),x)[0]%3==1
    tests=0
    for p in (3,11,43,67,107,163,379):
        k=Field(p)
        curve=Curve(k,True)
        orb=curve.orbit(curve.R)
        pts=set(orb)|{curve.add(pt,curve.T) for pt in orb}
        for pt in pts-{None,curve.T}:
            x,y=pt
            z=curve.add(pt,curve.T)[0]
            assert k.mul(x,z)==k.scale(-1,curve.D)
            assert k.div(x,curve.d)[0]
            assert k.div(k.plus(x,k.scale(7,z)),curve.d)[0]
            tests+=1
    # Graph exponent directions and both orders of D_r relative to t.
    profiles=0
    for b0,n,h0,s0 in product(range(-30,1,2),(2,20,80),range(-12,13),range(-11,12,2)):
        z0=n+2
        b=min(b0,s0)*z0
        for elevated in (False,True):
            bh=b+(abs(h0)*z0 if elevated else 0)
            eA=(n+3)+abs(h0)*z0
            t=bh-eA
            assert t%2 and t<min(0,s0*z0-n) and 2*bh>2*t
            profiles+=1
    return dict(group_translates=tests,graph_profiles=profiles,formal3=w)

def sparse(rows):
    return [[([(i,pow_) for i,pow_ in enumerate(exps) if pow_],int(a.p),int(a.q))
             for exps,a in row.terms()] for row in rows]
def evaluate(rows,vec):
    orders=[]
    for row in rows:
        val=Padic(0)
        for indices,num,den in row:
            term=Padic(num)/den
            for i,exp in indices: term*=vec[i]**exp
            val+=term
        orders.append(val.v)
    assert min(orders)>=TARGET,orders
    return min(orders)
def translate(pt,D,tor):
    x,y=pt
    return (-D/x,D*y/(x*x)) if tor else (x,y)

def witness(slots,o,n,tor,line,sign,rows):
    p=z.P
    i=1-o
    Ls,Rs=slots[o],slots[i]
    d=Rs.epsilon
    shift=d-Ls.epsilon
    assert shift>=0
    def res(t): return t.integer_residue(1)
    def nu(slot):return 1+4*slot.rho
    def mu(slot):return 1-slot.rho
    def gamma(slot):return 1+3*slot.rho
    def source(slot):
        if not n:return (Padic(1),Padic(1),Padic(1))
        x,y=slot.multiple(n)
        return (n*n*x,n**3*y,n*y/x)
    a,b,r=zip(*(source(slot) for slot in slots))
    F=57*lam*sum(x/slot.d0 for x,slot in zip(a,slots))
    root=contact(Padic(0),F)[line]
    derivative=contact(Padic(1),F)[line]-root
    M=-root/derivative+p
    l1,l2,l3,l4,B,L=contact(M,F)
    assert sum(t.v for t in (M,l1,l2,l3,l4,B,L))==1
    Tc=l1*l2/L
    A=13*l1*l2*l3*l4/(L*L*M)
    P=c*c*B*B/A
    T=A+P
    aT=-T.v
    assert (A.v,B.v,P.v,aT)==((1,0,-1,1) if line<4 else (0,1,2,0))
    scale=power(d)
    aa=res(nu(Ls)*scale*Ls.alpha/power(shift))
    bb=sign*res(mu(Rs)*scale*Rs.alpha)
    z0=aa*pow(aa+bb if not shift else bb,-1,p)%p
    deriv=-2*aa**2*pow(z0,-3,p)%p
    if not shift:deriv=(deriv+2*bb**2*pow(z0-1,-3,p))%p
    assert deriv
    c0,c1=Ls.annihilator,Rs.annihilator
    def refs(zz):
        label=int(solve_congruence((tor*c0//2,c0),(1+tor*c1//2,c1),
                                  (zz*power(shift),power(shift+2*d+2)))[0])
        data=[]
        for slot in slots:
            x0,y0=translate(slot.multiple(label),slot.D,tor)
            x1,y1=translate(slot.multiple(label-1),slot.D,tor)
            W=(y0+slot.R[1])/(x0-slot.R[0])
            assert W.v==-d and (W*(x1-slot.R[0])-slot.R[1]+y1).v>=TARGET
            data.append((x0,x1,W))
        x0,x1,W=zip(*data)
        dg=[nu(slot)**2*x0[j]-mu(slot)**2*x1[j] for j,slot in enumerate(slots)]
        Delta=sum(dg)
        E=T+sum(gamma(slot)*dg[j] for j,slot in enumerate(slots))
        assert E.v==-2*d
        return label,x0,x1,W,Delta,E
    def lift(Dp):
        zz=z0
        for k in range(1,2*d+2):
            label,x0,x1,W,Delta,E=refs(zz)
            error=Delta+T-Dp
            assert error.v>=k-2*d
            zz-=power(k)*(res(error*power(2*d-k))*pow(deriv,-1,p)%p) if k<=2*d else power(k)*(res(error/p)*pow(deriv,-1,p)%p)
        label,x0,x1,W,Delta,E=refs(zz)
        assert (Delta+T-Dp).v>=2
        def move(y):
            fields=[]
            scale_e=power(3*d-aT-Ls.epsilon)
            extra=int(solve_congruence((0,lcm(c0,c1)),(scale_e*y,scale_e*p*p))[0]) if n else 0
            for j,slot in enumerate(slots):
                if n:
                    index=n*label+extra
                    U=translate(slot.multiple(index),slot.D,n*tor%2)
                    V=translate(slot.multiple(index-n),slot.D,n*tor%2)
                    ell=n*(U[1]+V[1])/(U[0]-V[0])
                    h,q=n*n*U[0],n*n*V[0]
                else:
                    ell=W[j]+(power(d-aT)*y if j==o else 0)
                    s=1/(ell-1)
                    for _ in range(70):s=1/(ell-1-s)
                    if j!=o:s=1/s
                    h,q=(ell+1)/s,(ell+1)*s
                fields.append((ell,h,q))
            ell,h,q=zip(*fields)
            C=sum((h[j]-x0[j]+7*(q[j]-x1[j]))/slot.d0+
                 slot.rho*(nu(slot)**2*x0[j]+mu(slot)**2*x1[j])
                 for j,slot in enumerate(slots))
            J=sum(ell[j]-W[j] for j in range(2))
            K=sum(gamma(slot)*(ell[j]-W[j]) for j,slot in enumerate(slots))
            assert C.v>=-aT and min(J.v,K.v)>=d-aT
            return ell,h,q,C,J,K
        data=move(0)
        diff=res(power(aT)*(move(1)[3]-data[3]))
        assert diff
        if n:
            pred=(scale*W[o])**2/(Ls.d0*zz)
            if not shift:pred+=7*(scale*W[i])**2/(Rs.d0*(zz-1))
            pred=-2*pred/n
        else:pred=2*scale*W[o]/Ls.d0
        assert res(pred)==diff
        y=-res(power(aT)*data[3])*pow(diff,-1,p)%p
        Cstar=(int(sp.sqrt_mod(pow(corr,-1,p),p))*res(B))%p if aT else 0
        if aT:
            y+=p*((Cstar-res(move(y)[3]))*pow(diff,-1,p)%p)
        ell,h,q,C,J,K=move(y)
        assert (C-Cstar).v>=1
        return J,K,C,Delta,E,x0,x1,W,ell,h,q
    prelim=lift(0)
    correction=(-2*prelim[0].integer_residue(2-aT))%power(2-aT)
    J,K,C,Delta,E,x0,x1,W,ell,h,q=lift(correction)
    assert (J-prelim[0]).v>=2-aT
    U=((J+T)**2+T*Delta)/E
    R=C*C+T*U-B**2/corr
    V=K*K+(1+U)*Delta+2*J+T
    assert U.v>=2*d and R.v>=2-aT and V.v>=2-2*aT,(U.v,R.v,V.v)
    det=(1-c*c)*B**2
    G=(B*R*R-A*V*V)/det
    Y=(B*V*V-P*R*R)/det
    base=(1-c)*B
    H=base**2-2*R*V+G*Y
    assert (H/base**2-1).v>=1
    assert (base**2*H-(base**2-R*V)**2+A*B*(Y+c*B*G/A)**2).v>=TARGET
    sq=Padic(1)
    for _ in range(8):sq=(sq+(H/base**2)/sq)/2
    root=sq*base
    fields=x0,x1,W,a,b,r,ell,h,q
    vec=(Padic(n),Padic(n*n),*(a for pair in fields for a in coefficients(*pair,slots[0].rho)),
         M,Tc,A,P,U,R,V,G,Y,*(Padic(0) for _ in range(4)),root,root,root)
    return (R.v,V.v,H.v,evaluate(rows,vec))

def replay(rows,p,root,c0,c1,tor,ns):
    z.P=p
    power.cache_clear()
    Slot.multiple.cache_clear()
    rho=Padic(root_of_two(root).unit,cap=66 if p>1000 else 160)
    slots=Slot(rho,c0),Slot(-rho,c1)
    tests=[]
    for o in range(2):
        if slots[o].epsilon>slots[1-o].epsilon:continue
        for n,line,sign in product(ns,range(5),(-1,1)):
            item=witness(slots,o,n,tor,line,sign,rows)
            tests.append([o,n,line,sign,*item])
    assert len(tests)>0 and all(t[-2]==(2 if t[2]==4 else 0) for t in tests)
    return dict(p=p,orders=[c0,c1],tor=tor,eps=[s.epsilon for s in slots],lifts=len(tests),
                primary=sum(t[2]<4 for t in tests),fifth=sum(t[2]==4 for t in tests),
                zero=sum(t[1]==0 for t in tests),min_depth=min(a[-1] for a in tests),
                digest=sha256(json.dumps(tests,separators=(',',':')).encode()).hexdigest())
if __name__=='__main__':
    rows=equations()
    print(json.dumps(symbolic(rows),sort_keys=True),flush=True)
    print(json.dumps(inert(),sort_keys=True),flush=True)
    weights=sparse(rows)
    print(json.dumps(replay(weights,47,7,6,8,1,(0,1,-1,2)),sort_keys=True),flush=True)
    print(json.dumps(replay(weights,176081,9633,43993,2753,0,(0,1,-1,2)),sort_keys=True),flush=True)
