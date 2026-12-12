"""Finite plane incidence, jet, and congruence checks for the six-line chart.

These calculations do not evaluate the geometric coefficient search or
supply any assertion that the sample locks by themselves give defining data.
"""
from fractions import Fraction
from hashlib import sha256
from itertools import combinations as choose
from json import dumps
from math import comb, gcd as int_gcd
from sympy import symbols, Matrix, Rational, Poly, QQ, gcd, isprime
from lowconics25_20261212 import EXPECTED, forms, lines, pts, matrix, cross

X,Y=symbols('X Y')
def jet_system(lam,gam):
    points=[(Rational(b,1-lam*a), Rational(a-gam*b,1-lam*a)) for b,a in forms]
    mon=[(i,j) for j in range(6) for i in range(12-2*j)]
    data=[ [comb(i,p)*comb(j,q)*x**(i-p)*y**(j-q) if p<=i and q<=j else 0 for (i,j) in mon]
      for (x,y) in points for p in (0,1) for q in range(4-2*p)]
    m=Matrix(data)
    ker=m.nullspace()
    pol=[Poly(sum(a*X**i*Y**j for a,(i,j) in zip(v,mon)),X,Y,domain=QQ) for v in ker]
    assert m.shape==(36,42) and len(ker)==6
    assert max(i+2*j for p in pol for i,j in p.monoms())==11
    f=pol[0]
    for g in pol[1:]:
        f=gcd(f,g)
    assert f.as_expr()==1
    print('jets',lam,gam,'matrix',m.shape,'nullity',len(ker),'max weight 11, gcd 1')
def dot(u,v):
    return sum(a*b for a,b in zip(u,v))
def same(u,v):
    return cross(u,v)==(0,0,0)
def decorated_lines():
    for (i,j),P in pts.items():
        assert all(dot(P,lines[k]) for k in range(6) if k not in (i,j))
    bad=[]
    for f,g in choose(pts,2):
        l=cross(pts[f],pts[g])
        if any(same(l,u) for u in lines+[(0,0,1)]):continue
        n=sum(not dot(p,l) for p in pts.values())
        assert n==2
        bad.append(l)
    assert len(bad)==42 and all(not same(l,m) for l,m in choose(bad,2))
    print('crossings',len(pts),'lines with two crossings outside contacts and U',len(bad))
    return bad
def forbidden(J,q,gam,lam):
    G=(-lam*gam,gam,1)
    if any(dot(P,G)%q==0 for P in pts.values()):return True
    D=[(1-alpha*lam)%q for alpha in (0,2,3)]
    if not all(D):return True
    if sum((forms[j][0]-forms[j+1][0])*pow(D[j//2],-1,q) for j in (0,2,4))%q==0:
        return True
    if type(J) is tuple and len(J)==3:
        P=cross(G,J)
        U=P[2]
        if U%q==0:return True
        c=[dot(P,l)%q for l in lines]
        A=c[0]*c[2]*c[4]
        B=c[1]*c[3]*c[5]
        if not A*B%q or not (A-B)%q:return True
        return pow(-A*B,(q-1)//2,q)!=q-1
    A=matrix(J)
    if not A.det()%q:return True
    r,s=Matrix([1,0,-G[0]]),Matrix([0,1,-G[1]])
    disc=(r.T*A*s)[0]**2-(r.T*A*r)[0]*(s.T*A*s)[0]
    return pow(int(disc),(q-1)//2,q)!=q-1
def fixtures(bad):
    results=[]
    q=29
    qline=qall=1
    for J in bad+EXPECTED:
        while True:
            q+=56 # q=5 mod 8 and 1 mod 7
            if isprime(q) and all(any(x%q for x in cross(F,G)) for F,G in choose(pts.values(),2)):break
        gam,lam=next((g,l) for g in range(1,q) for l in range(1,q) if not forbidden(J,q,g,l))
        results.append((int(q),gam,lam))
        if len(J)==3:qline*=q
        qall*=q
    assert qline%8==1 and int_gcd(qline,7)==1
    print('lock triplets (q,gamma,lambda)',results)
    print('Qline',qline)
    print('Qstar',qall)
    print('lock digest',sha256(dumps(results,separators=(',',':')).encode('ascii')).hexdigest())
def margins():
    terms=[]
    for d in range(1,9):
        for s in range(0,21):
            if s<=3:
                if d==1 or (d==2 and s<2):continue
                k=d+s
            elif s==4:k=4
            else:k=s-d//2
            terms.append(Fraction(d+k-4,d))
    assert min(terms)>=Fraction(5,9)
    for p in range(12):
        for q in range(6):
            if p+2*q>11 or 2*p+q<4:continue
            for j in range(2,51):assert p*j+q*(j-1)>=2*j
    assert 8*3961==31688 and 11*36==396 and 2*30+396+2*11==478
    print('minimum rational slope in small degrees',min(terms))
if __name__=='__main__':
    jet_system(0,0)
    jet_system(3,5)
    margins()
    fixtures(decorated_lines())
