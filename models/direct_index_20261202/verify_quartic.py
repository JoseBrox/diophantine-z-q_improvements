#!/usr/bin/env python3
"""Exact compiler/replay; requires SymPy. Arithmetic premises are not tested."""
import argparse
import json
from math import isqrt, lcm
from pathlib import Path
import sympy as sp

C = sp.Symbol('C')  # fixed coefficient, never an unknown
A4,A3,A2,A1,A0 = -15125,77366218,-151547683050,98933750608581,-20236648618580625

def k(x): return x if isinstance(x,tuple) else (sp.sympify(x),sp.S.Zero)
def add(*xs):
    p=[k(x) for x in xs]; return tuple(sum(x[i] for x in p) for i in range(2))
def neg(x): return tuple(-a for a in k(x))
def sub(x,y): return add(x,neg(y))
def mul(x,y):
    a,b=k(x); c,d=k(y); return (a*c+2*b*d,a*d+b*c)
def sq(x): return mul(x,x)
def conj(x): a,b=k(x); return a,-b
def norm(x): a,b=k(x); return a*a-2*b*b
def div(x,y): return tuple(a/norm(y) for a in mul(x,conj(y)))
def ex(x): return tuple(sp.expand(a) for a in k(x))
a=k((sp.Integer(3),sp.Integer(-1))); D=sq(a)
R=((sp.Integer(1),sp.Integer(1)),(sp.Integer(0),sp.Integer(2)))
XP=(sp.Rational(57,8),sp.Rational(-7,2)); YP=(sp.Rational(-165,8),sp.Rational(417,32))

def build(nc, product=True, quotient=False):
    assert nc in (2,3)
    variables=[]; rows=[]; free=[]
    def v(name):
        x=sp.Symbol(name); assert x not in variables; variables.append(x); return x
    def f(name): return v(name+'a'),v(name+'b')
    def r(expr): rows.append(sp.expand(expr))
    def eq(x,y=0):
        for a_ in sub(x,y): r(a_)
    Y=[f('Y'+str(i)) for i in range(3)]
    free.extend(x for y in Y for x in y)
    def chart(name, ref=False):
        s,t,F,G,d=(f(name+j) for j in ('s','t','F','G','d'))
        eta=neg(add(t,div(add(YP,mul(D,d)),XP))) if ref else f(name+'eta')
        pi=add(eta,s,t)
        eq(d,mul(pi,F)); eq(d,mul(eta,G))
        eq(mul(D,add(F,G)),sub(mul(sub(s,t),eta),sq(t)))
        eq(1,sub(mul(d,sub(s,t)),mul(D,mul(F,G))))
        X=mul(eta,pi)
        if ref: eq(X,XP)
        return s,t,F,G,d,eta,X
    S,T,FH,GH,_,_,_=chart('h',True)
    pts=[]; xs=[]
    for i in range(3):
        p=str(i); s,t,F,G,d,eta,Xexpr=chart('p'+p)
        X=f('X'+p); eq(X,Xexpr); eq(Y[i],neg(add(mul(add(eta,t),X),mul(D,d))))
        b1,b2=v('b'+p),v('bprime'+p)
        r(norm(X)+b1*b1); r(norm(sub(X,a))+b2*b2)
        if quotient: free.append(b1)
        pts.append((s,t,F,G)); xs.append(X)
    U,V=add(*[add(X,a) for X in xs],20)
    lam=v('lam'); u,u2,u3=(v(j) for j in ('u','u2','u3'))
    eg,eg2=v('eg'),v('eg2')
    ts=[lam,lam+U+C]
    if nc==3:
        V2=v('V2'); r(V2-V*V); ts.append(lam+U+C+10+V2)
    qs=[]
    for j,tj in enumerate(ts):
        rr,ss,q,w,e=(v('c'+str(j)+name) for name in ('r','s','q','w','e'))
        r(rr-(32*tj)**2); r(ss-rr**2); r(q*w-1)
        r(e-(rr+A4-w)*ss-A3*rr); r(ss*e+A2*ss+A1*rr+A0); qs.append(q)
    c=sum(qs); r(u*c-1); r(u2-u*u); r(u3-u*u2)
    W=[]
    for j,(s,t,F,G) in enumerate([(S,T,FH,GH)]+pts):
        for n,Z in enumerate([F,conj(G)]):
            J=f('Jrec'+str(j)+str(n)); eq(mul(J,add(u,Z)),Z); W.append(J)
    L=[]
    for i,(s,t,F,G) in enumerate(pts):
        ell,E,B,J=(f('p'+str(i)+n) for n in ('L','E','B','J'))
        eq(mul(ell,s),mul(2,S)); eq(E,sub(mul(ell,conj(t)),mul(2,conj(T))))
        eq(B,sq(E)); eq(mul(J,add(u,B)),B); W.append(J); L.append(ell)
    Z,B,J=(f(n) for n in ('Z','BZ','JZ'))
    residual=sub(mul(sub(L[0],1),sub(L[1],1)),mul(2,sub(L[2],1))) if product else sub(add(L[0],L[1]),add(L[2],1))
    eq(Z,residual); eq(B,sq(Z)); eq(mul(J,add(u3,B)),B); W.append(J)
    r(u*eg-norm(add(*W))); r(eg2-eg*eg)
    for i,q in enumerate(qs):
        g,tau,tau2,dp=(v('g'+str(i)+n) for n in ('g','tau','tau2','d'))
        r(q*g-q*(1+eg2)-(c-q)**2); r((1+q)*tau-g); r(tau2-tau*tau); r(dp-7*q*tau2)
        e,p,q0,vv,ww,p2,q2=(v('pole'+str(i)+n) for n in ('e','p','q','v','w','p2','q2'))
        r(p2-p*p); r(q2-q0*q0); r(e*e+dp*p2-1); r(vv*ww-e*(1-dp)); r(vv*vv-ww*ww-dp*q2)
    assert len(variables)==(148 if nc==2 else 165)
    assert len(rows)==(131 if nc==2 else 146)
    assert len(free)==(9 if quotient else 6)
    # C is in the coefficient ring: all counted unknowns are explicit.
    polys=[sp.Poly(row,*variables,domain=sp.QQ.poly_ring(C)) for row in rows]
    assert all(p.total_degree()<=2 and not p.is_zero for p in polys)
    assert max(p.total_degree() for p in polys)==2
    assert set().union(*(row.free_symbols-{C} for row in rows))==set(variables)
    cleared=[]
    for p in polys:
        den=1
        for cf in p.coeffs():
            for x in sp.Poly(cf,C).coeffs(): den=lcm(den,int(sp.denom(x)))
        cleared.append(str(sp.expand(den*p.as_expr())))
    return {'variables':[str(x) for x in variables],'free':[str(x) for x in free],
            'fixed_coefficient':'C','quadratic_residuals':cleared,'degree':4}

def ecadd(P,Q):
    if P is None: return Q
    if Q is None: return P
    x,y=P; z,w=Q
    if x==z and add(y,w)==k(0): return None
    ell=div(sub(mul(3,sq(x)),D),mul(2,y)) if x==z else div(sub(w,y),sub(z,x))
    X=ex(sub(sq(ell),add(x,z))); Y=ex(sub(mul(ell,sub(x,X)),y))
    return X,Y

def ecmul(n,P):
    if n<0:return ecmul(-n,(P[0],neg(P[1])))
    A=None
    while n:
        if n&1:A=ecadd(A,P)
        n//=2
        if n:P=ecadd(P,P)
    return A

def pair_check(U,V,A):
    x,y=U; z,w=V; F,G=div(1,x),div(1,z); s,t=div(y,x),div(w,z)
    eta=div(mul(add(s,t),F),sub(G,F)); pi=add(eta,s,t); d=mul(eta,G)
    assert ex(sub(d,mul(pi,F)))==k(0)
    assert ex(sub(mul(D,add(F,G)),sub(mul(sub(s,t),eta),sq(t))))==k(0)
    assert ex(sub(1,sub(mul(d,sub(s,t)),mul(D,mul(F,G)))))==k(0)
    X=ex(mul(eta,pi)); Y=ex(neg(add(mul(add(eta,t),X),mul(D,d))))
    assert (X,Y)==A
    return eta,t,d

def exact_checks():
    rr=sp.Symbol('r'); assert sp.Poly(sp.prod(rr-x*x for x in [77,23,21,75,51]),rr).all_coeffs()==[1,A4,A3,A2,A1,A0]
    P=ecmul(2,R); assert P==(XP,YP)
    for h in (2,3,4):
        eta,t,d=pair_check(ecmul(h,P),ecmul(h-1,P),P)
        assert ex(sub(eta,neg(add(t,div(add(YP,mul(D,d)),XP)))))==k(0)
        for m in (-5,-3,-1,1,3,5):
            A=ecmul(m,R); pair_check(ecmul(h*m,R),ecmul((h-1)*m,R),A)
            for N in (-norm(A[0]),-norm(sub(A[0],a))):
                assert N>0 and isqrt(int(sp.numer(N)))**2==sp.numer(N) and isqrt(int(sp.denom(N)))**2==sp.denom(N)
    assert norm(R[0])==-1 and norm(sub(R[0],a))==-4 and norm(a)==7

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--export',type=Path); args=p.parse_args()
    exact_checks(); out={}
    for n in (2,3):
        for product in (False,True):
            for quotient in (False,True):
                d=build(n,product,quotient); key=f'{n}_{"mul" if product else "add"}_{"quotient" if quotient else "model"}'
                out[key]=d; print(key,len(d['variables']),len(d['quadratic_residuals']),len(d['free']))
    if args.export: args.export.write_text(json.dumps(out,indent=2)+'\n')
