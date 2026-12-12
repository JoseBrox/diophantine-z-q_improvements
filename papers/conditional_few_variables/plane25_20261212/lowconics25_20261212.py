"""Finite incidence check for the six-line chart in plane.md.

Linear and quadratic tests for Q-defined smooth conics with s_0 <= 1.
The conditional coefficient search only uses finite elimination in degree two,
so does not require the output of this script.
"""
from itertools import combinations as choose
from collections import Counter
from math import gcd,lcm
from sympy import Matrix, symbols, Poly, QQ, groebner
def cross(x,y):
    a,b,c=x
    d,e,f=y
    return b*f-c*e,c*d-a*f,a*e-b*d
def bil(x,y):
    a,b,c=x; d,e,f=y
    return a*d,a*e+b*d,a*f+c*d,b*e,b*f+c*e,c*f
def matrix(v):
    a,b,c,d,e,f=v
    return Matrix([[a,b,c],[b,d,e],[c,e,f]])
def flatten(M):
    return M[0,0],M[0,1],M[0,2],M[1,1],M[1,2],M[2,2]
def normalize(v):
    den=lcm(*(x.q for x in v))
    v=tuple(int(x*den) for x in v)
    d=gcd(*v)
    if next(x for x in v if x)<0:d=-d
    return tuple(x//d for x in v)
forms=[(1,0),(2,0),(3,2),(5,2),(13,3),(19,3)]
lines=[(1,-a,-b) for b,a in forms]
keys=list(range(6))
pairs=list(choose(keys,2))
pts={(i,j):cross(lines[i],lines[j]) for i,j in pairs}
def incidence():
    # Simple graph on six vertices, each degree at most two.
    for e in range(7):
      for edges in choose(pairs,e):
        adj=[[] for _ in keys]
        for i,j in edges:
            adj[i].append(j)
            adj[j].append(i)
        if max(map(len,adj))>2:continue
        lone=[i for i in keys if len(adj[i])==1]
        null=[i for i in keys if not adj[i]]
        for k in [None]+lone:
            tt=[i for i in lone if i!=k]
            if any(i in tt and j in tt for i,j in edges):continue
            yield edges,adj,tt,null
def candidates():
    for edges,adj,tt,null in incidence():
        primal=[bil(pts[e],pts[e]) for e in edges]
        dual=[bil(lines[i],lines[i]) for i in tt+null]
        for i in tt:
            j=adj[i][0]
            xy=pts[tuple(sorted([i,j]))]
            extra=next(cross(lines[i],L) for L in lines if cross(xy,cross(lines[i],L))!=(0,0,0))
            primal.append(bil(xy,extra))
            dual.append(bil(lines[i],lines[j]))
        pr=Matrix(primal) if primal else Matrix.zeros(0,6)
        du=Matrix(dual) if dual else Matrix.zeros(0,6)
        pker=pr.nullspace()
        if not pker:continue
        dker=du.nullspace()
        if not dker:continue
        if len(pker)<=len(dker):
            yield pker, [lines[i] for i in null], False, (edges,tt,null)
        else:
            yield dker,[pts[ij] for ij in edges if not set(ij).intersection(tt)],True,(edges,tt,null)

def solutions(ker,conds,dual,raw):
    x,y=symbols('x y')
    for j in reversed(range(len(ker))):
        v=ker[j]
        for k,r in enumerate((x,y)[:j]):v=v+ker[k]*r
        A=matrix(v)
        AA=A.adjugate()
        eq=[sum(x*y for x,y in zip(bil(p,p),flatten(AA))) for p in conds]
        eq=[e.expand() for e in eq if e!=0]
        if not j:
            if eq:continue
            sols=[()]
        else:
            assert eq
            vs=(x,y)[:j]
            pols=groebner(eq,*vs,order='lex',domain=QQ)
            if pols.contains(1+0*x):continue
            if not pols.is_zero_dimensional:
                assert pols.contains(A.det())
                continue
            if j==1:
                sols=[(z,) for z in Poly(pols[-1],x,domain=QQ).ground_roots()]
            else:
                Y=Poly(pols[-1],y,domain=QQ)
                sols=[]
                for b in Y.ground_roots():
                    X=Poly(pols[0].subs(y,b),x,domain=QQ)
                    assert not X.is_zero
                    for a in X.ground_roots():
                        if all(e.subs({x:a,y:b})==0 for e in eq):sols.append((a,b))
        for sol in sols:
            M=(AA if dual else A).subs(dict(zip((x,y),sol)))
            if M.det():yield normalize(flatten(M)),raw
EXPECTED=[
 (2, -3, -56, 0, 75, 254),
 (2, -5, -48, 12, 53, 286),
 (14, -13, -48, -12, -17, 34),
 (10, -11, -18, 12, 53, 98),
 (6, -1, 22, -12, -35, -146),
 (18, -23, -88, 12, 71, 302),
]
def enumerate_conics():
    ranks=Counter()
    Cs={}
    for args in candidates():
        ker,conds,dual,raw=args
        ranks[len(ker),len(conds),dual]+=1
        for C,raw in solutions(*args):
            Cs[C]=raw
    assert set(Cs)==set(EXPECTED)
    for C in Cs:
        # Count simple contacts directly from tangencies and crossings.
        A=matrix(C)
        B=A.adjugate()
        total=0
        for i,L in enumerate(lines):
            if (Matrix(L).T*B*Matrix(L))[0]==0:continue
            cnt=sum((Matrix(p).T*A*Matrix(p))[0]==0 for edge,p in pts.items() if i in edge)
            assert cnt<=2
            total+=2-cnt
        assert total<=1
    return ranks,Cs
if __name__=='__main__':
    ranks,Cs=enumerate_conics()
    print('Incidences by kernel dimension, remaining equations, dual model')
    print(dict(sorted(ranks.items())))
    print('Smooth Q-conics with at most one simple contact',len(Cs))
    for k,r in Cs.items():
        print(k,r)
