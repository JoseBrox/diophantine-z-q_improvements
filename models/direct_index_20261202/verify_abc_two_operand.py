#!/usr/bin/env python3
"""Exact coefficient compiler for the 103-coordinate conditional abc graphs."""
import argparse
import json
from math import lcm
from pathlib import Path
import sympy as sp
from verify_quartic import add, neg, sub, mul, sq, conj, norm, div, a, D, XP, YP, exact_checks

B = sp.Symbol('B')  # fixed coefficient, not a counted coordinate

def build(product=True):
    variables=[]; rows=[]
    def v(name):
        x=sp.Symbol(name); assert x not in variables; variables.append(x); return x
    def f(name): return v(name+'a'),v(name+'b')
    def r(expr): rows.append(sp.expand(expr))
    def eq(x,y=0):
        for z in sub(x,y): r(z)
    X=[v('X'+str(i)) for i in range(1,4)]
    Y=[v('Y'+str(i)) for i in range(1,3)]
    r(X[2]-(X[0]*X[1] if product else X[0]+X[1]))
    for xi,yi in zip(X,Y): r(yi-xi*xi-1)
    def chart(name, ref=False):
        s,t,F,G,d=(f(name+j) for j in ('s','t','F','G','d'))
        eta=neg(add(t,div(add(YP,mul(D,d)),XP))) if ref else f(name+'eta')
        pi=add(eta,s,t)
        eq(d,mul(pi,F)); eq(d,mul(eta,G))
        eq(mul(D,add(F,G)),sub(mul(sub(s,t),eta),sq(t)))
        eq(1,sub(mul(d,sub(s,t)),mul(D,mul(F,G))))
        Xa=mul(eta,pi)
        if ref: eq(Xa,XP)
        return s,t,F,G,Xa
    ref=chart('h',True); S,T0=ref[:2]
    pts=[chart('p'+str(i)) for i in range(2)]
    T=v('T'); r(T-20-2*add(*(add(p[4],a) for p in pts))[0])
    Y2=[v('Ysq'+str(i)) for i in range(2)]
    for y,y2 in zip(Y,Y2): r(y2-y*y)
    L,L2,T2,M=(v(n) for n in ('L','L2','T2','M'))
    r(L-sum(y*y for y in Y2)); r(L2-L*L); r(T2-T*T); r(M-B-2*(L2*L2+T2*T2))
    c,u,z,rx,ry,sx,sy,F,Hy=(v(n) for n in ('c','u','z','rx','ry','sx','sy','F','Hy'))
    xx,yy=M+16-z,M+16+z
    r(c*u-1); r(rx-xx*xx); r(ry-yy*yy); r(sx-rx*rx); r(sy-ry*ry)
    def q(rr,ss): return ss**2-130*rr*ss+5073*ss-55120*rr+50176
    r(u*F-q(rx,sx)); r(Hy*sy-q(ry,sy)); r(F*Hy-Hy*Hy-3*u*F)
    W=[]
    for i,(_,_,Fa,Ga,_) in enumerate([ref]+pts):
        for j,V in enumerate([Fa,conj(Ga)]):
            J=f('Jrec'+str(i)+str(j)); eq(mul(J,add(u,V)),V); W.append(J)
    for i,(s,t,_,_,_) in enumerate(pts):
        for j,expr in enumerate([sub(mul(Y[i],s),mul(2,S)),sub(mul(Y[i],conj(t)),mul(2,conj(T0)))]):
            C,A,J=(f('p'+str(i)+str(j)+n) for n in ('C','A','J'))
            eq(C,expr); eq(A,sq(C)); eq(mul(J,add(u,A)),A); W.append(J)
    N,alpha,tau,tau2,dp=(v(n) for n in ('N','alpha','tau','tau2','dp'))
    r(N-norm(add(*W))); r(alpha-u-N*N); r((1+alpha)*tau-alpha); r(tau2-tau*tau); r(u*dp-7*tau2)
    e,p,q0,vv,ww,p2,q2=(v('pole'+n) for n in ('e','p','q','v','w','p2','q2'))
    r(p2-p*p); r(q2-q0*q0); r(e*e+dp*p2-1); r(vv*ww-e*(1-dp)); r(vv*vv-ww*ww-dp*q2)
    assert len(variables)==103 and len(rows)==90
    polys=[sp.Poly(row,*variables,domain=sp.QQ.poly_ring(B)) for row in rows]
    assert all(p.total_degree()<=2 and not p.is_zero for p in polys)
    assert max(p.total_degree() for p in polys)==2
    assert set().union(*(row.free_symbols-{B} for row in rows))==set(variables)
    cleared=[]
    for p in polys:
        den=1
        for cf in p.coeffs():
            for x in sp.Poly(cf,B).coeffs(): den=lcm(den,int(sp.denom(x)))
        cleared.append(str(sp.expand(den*p.as_expr())))
    return {'variables':[str(x) for x in variables],'free':[str(x) for x in X],
            'fixed_coefficient':'B','quadratic_residuals':cleared,'degree':4}

def check():
    r=sp.Symbol('r')
    assert sp.expand(sp.prod(r-n*n for n in (1,4,7,8)))==r**4-130*r**3+5073*r**2-55120*r+50176
    assert sp.Rational(197,100)-sp.Rational(1001,997)**2>0
    exact_checks()

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--export',type=Path); args=p.parse_args()
    check(); out={}
    for op in ('add','mul'):
        d=build(op=='mul'); out[op]=d; print(op,len(d['variables']),len(d['quadratic_residuals']),len(d['free']))
    if args.export: args.export.write_text(json.dumps(out,indent=2)+'\n')
